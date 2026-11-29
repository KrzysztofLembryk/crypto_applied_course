import re
import unicodedata
import math
from collections import Counter

ENGLISH_FREQUENCIES = (
    0.0812, 0.0149, 0.0271, 0.0432, 0.1202, 0.0230, 0.0203,
    0.0592, 0.0731, 0.0010, 0.0069, 0.0398, 0.0261, 0.0695,
    0.0768, 0.0182, 0.0011, 0.0602, 0.0628, 0.0910, 0.0288,
    0.0111, 0.0209, 0.0021, 0.0211, 0.0007,
)
ENGLISH_ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
DIR = "./cc1_ciphertexts/"

def read_file(path: str) -> str:
    with open(path, "r", encoding="utf-8") as file:
        return "".join(line for line in file if not line.startswith("#"))

def normalize_text(
    text: str,
    alphabet: list[str],
    keep_whitespace: bool = False,
) -> str:
    text = unicodedata.normalize("NFC", text).upper()
    allowed = set(alphabet)

    result = []
    for char in text:
        if char in allowed:
            result.append(char)
        elif keep_whitespace and char.isspace():
            result.append(char)

    return "".join(result)

def kasiski(s, min_num = 3, alphabet: str = ENGLISH_ALPHABET):
    # s = normalize_text(s, list(alphabet))
    out = ''

    matches = []
    found = {}
    for k in range(min_num, len(s) // 2):
        found[k] = {}
        shouldbreak = True
        for i in range(0, len(s) - k):
            v = s[i:i+k]
            if v not in found[k]:
                found[k][v] = 1
            else:
                found[k][v] += 1
                shouldbreak = False

        if shouldbreak:
            break

        for v in found[k]:
            if found[k][v] > 2:
                matches.append(v)

    out += "Length  Count  Word        Factor  Location (distance)\n"
    out += "======  =====  ==========  ======  ===================\n"
    keylens = {}
    factors = []
    for v in matches:
        k = len(v)
        p = []
        for i in range(len(s)):
            if s[i:i+k] == v:
                p.append(i)

        # assuming len(p) > 1
        factor = p[1] - p[0]
        for i in range(2, len(p)):
            factor = math.gcd(factor, p[i] - p[i - 1])

        locations = ""
        for i in range(len(p)):
            locations += "%d " % p[i]
            if i > 0:
                locations += "(%d) " % (p[i] - p[i-1])
        factors.append(factor)
        out += "%6d  %5d  %10s  %6d  %s\n" % (k, found[k][v], v, factor, locations)

    return out, factors

def index_of_coincidence(ciphered_text: str, alphabet: str = ENGLISH_ALPHABET):
    letters_only = [character for character in ciphered_text if character in alphabet]

    text_len = len(letters_only)

    if text_len < 2:
        raise ValueError("At least two English letters are required")

    # two randomly chosen source language letters are the same case-insensitive 
    k_p = 0.067      
    # the probability of a coincidence for a uniform random selection from the 
    # alphabet
    k_t = 0.0385 

    letter_freq = {}

    for letter in alphabet:
        letter_freq[letter] = 0

    for c in letters_only:
        letter_freq[c] = letter_freq[c] + 1

    # Key len estimate
    freq_sum = 0
    for val in letter_freq.values():
        freq_sum += val * (val - 1)

    k_0 = freq_sum / (text_len * (text_len - 1))

    return (k_p - k_t) / (k_0 - k_t)

def dist_from_estimated_key(candidate_key_len: int, estimated_key_len: float):
    # candidate_key_len we get from kasiski
    # estimated_key_len we get from index of coincidence
    return abs(candidate_key_len - estimated_key_len)

def most_probable_key_lengths(
    estimated_key_length: float,
    factors: list[int],
    nbr_of_key_lens_to_return: int = 3,
) -> list[int]:
    # We return key lens most likely to be the Vigenere key length
    if nbr_of_key_lens_to_return < 1:
        raise ValueError("number_of_key_lens_to_return must be positive")

    candidate_counts = {}
    for candidate in factors:
        if isinstance(candidate, int) and candidate > 0:
            candidate_counts[candidate] = candidate_counts.get(candidate, 0) + 1

    # Store each candidate with its score and distance from the IoC estimate.
    ranked_candidates = []
    for candidate, count in candidate_counts.items():
        distance = abs(candidate - estimated_key_length)
        score = count / (1 + distance)
        ranked_candidates.append((score, distance, candidate))

    # We prefer higher scores then candidates closer to the estimate,
    # we smaller candidates needed to break ties.
    ranked_candidates.sort(key=lambda item: (-item[0], item[1], item[2]))

    # We return only nbr_of_key_lens_to_return candidates
    return [
            candidate
            for _score, _distance, candidate in ranked_candidates[:nbr_of_key_lens_to_return]
        ]

def _chi_squared_score(text: str, shift: int) -> float:
    counts = [0] * 26

    # For every letter in ciphered text, we firstly convert it to numeric index so 
    # that we start from 0, then we apply caesar shift and then count how many 
    # letters of given type we have
    for character in text:
        letter_number = ord(character) - ord("A")
        decrypted_number = (letter_number - shift) % 26
        counts[decrypted_number] += 1

    text_length = len(text)
    chi_squared_total = 0

    # Then we compare if just calculated count of letters is similar to the 
    # expected count based on English letter frequencies (In the end I decided I 
    # don't have enough time for solving the Polish cipher)
    for letter_number in range(26):
        expected_frequency = ENGLISH_FREQUENCIES[letter_number]
        expected_count = text_length * expected_frequency
        observed_count = counts[letter_number]

        difference = observed_count - expected_count
        chi_squared_total += difference ** 2 / expected_count

    return chi_squared_total

def recover_vigenere_key(
        ciphered_text: str, 
        key_length: int, 
        alphabet: str = ENGLISH_ALPHABET
    ) -> str:
    # We recover a Vigenere key using chi-squared
    if key_length < 1:
        raise ValueError("key_length must be positive")

    normalized_ciphered_text = normalize_text(ciphered_text, list(alphabet))
    key = []

    for position in range(key_length):
        column = normalized_ciphered_text[position::key_length]
        if not column:
            raise ValueError("key_length cannot exceed the number of letters")

        best_shift = 0
        best_score = _chi_squared_score(column, best_shift)

        # We do every caesar shift and take one with best score
        for shift in range(1, 26):
            score = _chi_squared_score(column, shift)

            if score < best_score:
                best_shift = shift
                best_score = score

        key_letter = chr(ord("A") + best_shift)
        key.append(key_letter)

    return "".join(key)

def decrypt_vigenere(ciphered_text: str, key: str, alphabet: str = ENGLISH_ALPHABET) -> str:
    key = normalize_text(key, list(alphabet))

    decrypted = []
    key_position = 0

    for character in ciphered_text:
        if character.isalpha() and character.upper() in alphabet:
            shift = ord(key[key_position % len(key)]) - ord("A")
            offset = ord("A")
            decrypted.append(
                chr((ord(character) - offset - shift) % 26 + offset)
            )
            key_position += 1
        else:
            decrypted.append(character)

    return "".join(decrypted)


def break_vigenere(
        ciphered_text: str, 
        key_length: int, 
        alphabet: str = ENGLISH_ALPHABET
    ) -> tuple[str, str]:
    normalized_ct = normalize_text(ciphered_text, list(alphabet))
    key = recover_vigenere_key(normalized_ct, key_length)
    return key, decrypt_vigenere(normalized_ct, key)


def main():

    # ciphered_text = input("Enter ciphered text: ")
    ciphered_text = read_file(DIR + "V2.txt")
    normalized_ciphered_text = normalize_text(ciphered_text, list(ENGLISH_ALPHABET))
    est_key_len = index_of_coincidence(normalized_ciphered_text)

    print("estimate key len: ", est_key_len)

    str_out, factors = kasiski(normalized_ciphered_text)

    print(str_out)

    probable_key_lengths = most_probable_key_lengths(est_key_len, factors)
    print("most probable key len: ", probable_key_lengths)

    for key_len in probable_key_lengths:
        key, plaintext = break_vigenere(normalized_ciphered_text, key_len)
        print("recovered key: ", key)
        print("plaintext: ", plaintext)
        print("#########################################################")



if __name__ == "__main__":
    main()