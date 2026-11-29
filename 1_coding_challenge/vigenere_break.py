import re
import math
from collections import Counter

ENGLISH_FREQUENCIES = (
    0.0812, 0.0149, 0.0271, 0.0432, 0.1202, 0.0230, 0.0203,
    0.0592, 0.0731, 0.0010, 0.0069, 0.0398, 0.0261, 0.0695,
    0.0768, 0.0182, 0.0011, 0.0602, 0.0628, 0.0910, 0.0288,
    0.0111, 0.0209, 0.0021, 0.0211, 0.0007,
)


def normalize(s):
    s = s.strip().upper()
    s = re.sub(r'[^A-Z]+', '', s)
    return s

def kasiski(s, min_num = 3):
    s = normalize(s)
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

# Works for English alphabet only
def index_of_coincidence(ciphered_text: str):

    ALPHABET = [
        "a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m",
        "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z",
    ]
    size_of_alphabet = 26
    ciphered_text = ciphered_text.lower()
    letters_only = [character for character in ciphered_text if character in ALPHABET]

    text_len = len(letters_only)

    if text_len < 2:
        raise ValueError("At least two English letters are required")

    # two randomly chosen source language letters are the same case-insensitive 
    k_p = 0.067      
    # the probability of a coincidence for a uniform random selection from the 
    # alphabet
    k_t = 0.0385 

    letter_freq = {}

    for letter in ALPHABET:
        letter_freq[letter] = 0

    for c in letters_only:
        letter_freq[c] = letter_freq[c] + 1

    # Key len estimate
    freq_sum = 0
    for val in letter_freq.values():
        freq_sum += val * (val - 1)

    k_0 = freq_sum / (text_len * (text_len - 1))

    return (k_p - k_t) / (k_0 - k_t)

def dist_from_estimate_key(factor: int, est_key_len: float):
    return abs(factor - est_key_len)

def most_probable_key_lengths(
    estimated_key_length: float,
    factors: list[int],
    number_of_values: int = 3,
) -> list[int]:
    """Return factor values most likely to be the Vigenere key length."""
    if number_of_values < 1:
        raise ValueError("number_of_values must be positive")

    factor_counts = Counter(
        factor for factor in factors
        if isinstance(factor, int) and factor > 0
    )

    ranked_factors = sorted(
        factor_counts,
        key=lambda factor: (
            -factor_counts[factor]
            / (1 + abs(factor - estimated_key_length)), # score
            dist_from_estimate_key(factor, estimated_key_length),
            factor,
        ),
    )

    return ranked_factors[:number_of_values]


def _chi_squared_score(text: str, shift: int) -> float:
    """Score one Caesar shift against expected English letter frequencies."""
    counts = [0] * 26
    for character in text:
        decrypted = (ord(character) - ord("A") - shift) % 26
        counts[decrypted] += 1

    text_length = len(text)
    return sum(
        (
            counts[index] - text_length * expected_frequency
        ) ** 2 / (text_length * expected_frequency)
        for index, expected_frequency in enumerate(ENGLISH_FREQUENCIES)
    )


def recover_vigenere_key(ciphered_text: str, key_length: int) -> str:
    """Recover a Vigenere key using chi-squared English frequency analysis."""
    if key_length < 1:
        raise ValueError("key_length must be positive")

    letters = normalize(ciphered_text)
    if not letters:
        raise ValueError("ciphered_text must contain English letters")

    key = []
    for position in range(key_length):
        column = letters[position::key_length]
        if not column:
            raise ValueError("key_length cannot exceed the number of letters")

        best_shift = min(
            range(26),
            key=lambda shift: _chi_squared_score(column, shift),
        )
        key.append(chr(ord("A") + best_shift))

    return "".join(key)


def decrypt_vigenere(ciphered_text: str, key: str) -> str:
    """Decrypt Vigenere text while preserving non-letter characters."""
    key = normalize(key)
    if not key:
        raise ValueError("key must contain English letters")

    decrypted = []
    key_position = 0
    for character in ciphered_text:
        if character.isalpha() and character.upper() in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
            shift = ord(key[key_position % len(key)]) - ord("A")
            offset = ord("A") if character.isupper() else ord("a")
            decrypted.append(
                chr((ord(character) - offset - shift) % 26 + offset)
            )
            key_position += 1
        else:
            decrypted.append(character)

    return "".join(decrypted)


def break_vigenere(ciphered_text: str, key_length: int) -> tuple[str, str]:
    """Return the recovered key and plaintext for a known key length."""
    key = recover_vigenere_key(ciphered_text, key_length)
    return key, decrypt_vigenere(ciphered_text, key)


def main():
    # Zad DOMOWE
    # Wziać te wersje w cyberchefie, która ma take Nth bytes
    # nastepny tydzine przygotowac kod rozwiazania plus cyberchef rozwiazanie, recipe

    # ciphered_text = input("Enter ciphered text: ")
    ciphered_text = """XSSGROW HM EVT TAGFGK AMI MV FO UNJK SYWRT QHYRSVT ZU HKW AYN. ZLROZNR LCU LHZ MGMSBUNZOCQ GF OLX IVSONJOSU. OHZRXCIB QAJOOQK AMI LLRN WHZ UB SSROC T YIZWEZ OG WG BZ QTKI DW GNK PUAGVHBLV KB GNKWU JEOYKU FI BUK YISWRDRMLRNMAZ UT WZE DRWPEX ISLGWUK OI AAHX DPRE NOYW DJRX HRN EUGZ RLKCJZXYMOA GNKM PSY CEOL QKLR"""

    est_key_len = index_of_coincidence(ciphered_text)
    print("estimate key len: ", est_key_len)

    str_out, factors = kasiski(ciphered_text)

    print(str_out)

    probable_key_lengths = most_probable_key_lengths(est_key_len, factors)
    print("most probable key len: ", probable_key_lengths)

    if probable_key_lengths:
        key, plaintext = break_vigenere(ciphered_text, probable_key_lengths[0])
        print("recovered key: ", key)
        print("plaintext: ", plaintext)



if __name__ == "__main__":
    main()