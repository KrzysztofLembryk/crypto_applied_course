import math, random, re, string, zipfile, sys
from collections import Counter
from manual_utils import read_file, normalize_text
from manual_utils import (
    POLISH_LETTER_FREQ,
    read_file,
    normalize_text,
)

POLISH_ALPHABET = "AĄBCĆDEĘFGHIJKLŁMNŃOÓPRSŚTUWYZŹŻ"
POLISH_LETTERS_BY_MOST_FREQ = "".join(
    sorted(
        POLISH_LETTER_FREQ, 
        key=lambda x: POLISH_LETTER_FREQ[x],
        reverse=True
    )
)

ENGLISH_ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
ENGLISH_LETTERS_BY_MOST_FREQ = "ETAOINSHRDLCUMWFGYPBVKJXQZ"

def load_corpus(zip_path, alphabet, encoding="utf-8"):
    texts = []

    with zipfile.ZipFile(zip_path) as archive:
        for name in archive.namelist():
            if name.endswith("/"):
                continue

            text = archive.read(name).decode(encoding)
            texts.append(normalize_text(text, alphabet))

    return "".join(texts)

def build_4grams(corpus):
    counts = Counter(corpus[i:i+4] for i in range(len(corpus) - 3))
    total = sum(counts.values())
    # we take log probabilites for all 4grams cause if we were to multiply 
    # probabilities we would get really small values
    log_probs = {four_gram: math.log10(c / total) for four_gram, c in counts.items()}
    # for unseen fourgrams we also must set a probability
    floor = math.log10(0.01 / total)
    return log_probs, floor

def score(text, log_probs, floor, ignore_whitespace=False):
    # We sum up all log probs of 4grams present in text 
    chunks = text.split() if ignore_whitespace else [text]

    return sum(
        log_probs.get(chunk[i:i + 4], floor)
        for chunk in chunks
        for i in range(len(chunk) - 3)
    )
    # return sum(log_probs.get(text[i:i+4], floor) for i in range(len(text) - 3))

def decrypt(ciphered_text, mapping, alphabet):
    # mapping[i] = plaintext letter for cipher letter A[i]
    mapping = "".join(mapping)
    return ciphered_text.translate(str.maketrans(alphabet, mapping))

def initial_mapping(ciphered_text, alphabet, letters_order):
    # We create a mapping in which most frequent letter in ciphered text is mapped
    # to the most frequent letter in english alphabet. 
    # But returned mapping is in alphabetic order, so mapping[0] = x says that
    # ciphered letter 'A' is mapped to x
    if len(letters_order) != len(alphabet):
        raise ValueError("letters_order and alphabet must have the same length")

    letter_counts = {}
    for letter in ciphered_text:
        if letter.isspace():
            continue
        if letter not in alphabet:
            raise ValueError(f"Character {letter!r} is not in the selected alphabet")
        letter_counts[letter] = letter_counts.get(letter, 0) + 1

    # we sort from most frequent to least
    ranked_cipher_letters = sorted(
        letter_counts,
        key=lambda letter: letter_counts[letter],
        reverse=True,
    )

    for letter in alphabet:
        if letter not in letter_counts:
            ranked_cipher_letters.append(letter)

    mapping = [""] * len(alphabet)
    for cipher_letter, plain_letter in zip(ranked_cipher_letters, letters_order):
        cipher_index = alphabet.index(cipher_letter)
        mapping[cipher_index] = plain_letter

    return "".join(mapping)

def hill_climb(
    ciphered_text,
    fourgram_log_probs,
    floor,
    alphabet,
    letters_order,
    restarts=20,
    max_failed_mapping_changes=2500,
    seed=None,
    ignore_whitespace=False,
):
    rng = random.Random(seed)
    best_mapping, best_score = None, -1e18

    for restart in range(restarts):
        if restart == 0:
            mapping = list(initial_mapping(ciphered_text, alphabet, letters_order))
        else:
            mapping = rng.sample(alphabet, len(alphabet))

        current_score = score(
            decrypt(ciphered_text, mapping, alphabet),
            fourgram_log_probs,
            floor,
            ignore_whitespace
        )
        failed_changes = 0

        while failed_changes < max_failed_mapping_changes:
            # we randomly switch characters in our mapping and check the score
            i, j = rng.sample(range(len(alphabet)), 2)
            mapping[i], mapping[j] = mapping[j], mapping[i]

            new_score = score(
                decrypt(ciphered_text, mapping, alphabet),
                fourgram_log_probs,
                floor,
                ignore_whitespace
            )

            if new_score > current_score:
                # if new score is better, we update the curr_score and don't undo the
                # mapping change
                current_score = new_score
                failed_changes = 0
            else:
                # we undo the random change since we got worse score
                mapping[i], mapping[j] = mapping[j], mapping[i]
                failed_changes += 1

        if current_score > best_score:
            best_score = current_score
            best_mapping = "".join(mapping)

    return best_mapping, best_score


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print(f"Usage: ./hill_climb 'path_to_ciphered_text' 'path_to_zip_file'")
        exit()

    is_polish = True
    alphabet = POLISH_ALPHABET if is_polish else ENGLISH_ALPHABET
    letters_order = ( POLISH_LETTERS_BY_MOST_FREQ if is_polish 
                        else ENGLISH_LETTERS_BY_MOST_FREQ
                    )
    ignore_whitespace = False
    ciphered_text = read_file(sys.argv[1])
    ciphered_text = normalize_text(ciphered_text, list(alphabet), keep_whitespace=ignore_whitespace)

    # requires to pass path to the zip file with some english books/texts
    log_probs, floor = build_4grams(load_corpus(sys.argv[2], alphabet, encoding="latin-1"))

    key, score_value = hill_climb(
        ciphered_text, 
        log_probs, 
        floor, 
        alphabet,
        letters_order,
        seed=1
        )

    print("key (cipher A..Z -> plain):", key)
    print(decrypt(ciphered_text, key, alphabet))