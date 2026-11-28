import math, random, unicodedata

ENGLISH_ALPHABET = list("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
POLISH_ALPHABET = list("AĄBCĆDEĘFGHIJKLŁMNŃOÓPRSŚTUWYZŹŻ")

ENGLISH_LETTER_FREQ = {
    'E' : 12.0,
    'T' : 9.10,
    'A' : 8.12,
    'O' : 7.68,
    'I' : 7.31,
    'N' : 6.95,
    'S' : 6.28,
    'R' : 6.02,
    'H' : 5.92,
    'D' : 4.32,
    'L' : 3.98,
    'U' : 2.88,
    'C' : 2.71,
    'M' : 2.61,
    'F' : 2.30,
    'Y' : 2.11,
    'W' : 2.09,
    'G' : 2.03,
    'P' : 1.82,
    'B' : 1.49,
    'V' : 1.11,
    'K' : 0.69,
    'X' : 0.17,
    'Q' : 0.11,
    'J' : 0.10,
    'Z' : 0.07 
}

POLISH_LETTER_FREQ = {
    "A": 8.91,
    "I": 8.21,
    "O": 7.75,
    "E": 7.66,
    "Z": 5.64,
    "N": 5.52,
    "R": 4.69,
    "W": 4.65,
    "S": 4.32,
    "T": 3.98,
    "C": 3.96,
    "Y": 3.76,
    "K": 3.51,
    "D": 3.25,
    "P": 3.13,
    "M": 2.80,
    "U": 2.50,
    "J": 2.28,
    "L": 2.10,
    "Ł": 1.82,
    "B": 1.47,
    "G": 1.42,
    "Ę": 1.11,
    "H": 1.08,
    "Ą": 0.99,
    "Ó": 0.85,
    "Ż": 0.83,
    "Ś": 0.66,
    "Ć": 0.40,
    "F": 0.30,
    "Ń": 0.20,
    "Ź": 0.06,
}

def read_file(path: str) -> str:
    with open(path, "r", encoding="utf-8") as file:
        return "".join(line for line in file if not line.startswith("#"))

def normalize_text(text: str, alphabet: list[str]) -> str:
    text = unicodedata.normalize("NFC", text).upper()
    allowed = set(alphabet)
    return "".join(c for c in text if c in allowed)

def calc_letter_freqs_in_text(text: str, is_polish: bool = False) -> dict:

    if len(text) == 0:
        return {}

    alphabet = POLISH_ALPHABET if is_polish else ENGLISH_ALPHABET
    freqs = {c: 0 for c in alphabet}

    for c in text.upper():
        if c not in freqs:
            raise RuntimeError(f"encountered non-alphabetic character: {c}")
        freqs[c] += 1

    total_chars = len(text)

    percentages = {
        c: count / total_chars * 100
        for c, count in freqs.items()
    }

    return dict(sorted(percentages.items(), key=lambda item: item[1], reverse=True))

def sorted_by_freq(freq: dict) -> list[str]:
    # sorted() sorts in ascending order by default (smallest to largest)
    return [c for c, _ in sorted(freq.items(), key=lambda kv: -kv[1])]

def initial_cipher_to_plain_letter_mapping(
        cipher_freqs: dict, 
        expected_freqs: dict, 
        alphabet: list[str]
    ) -> dict:
    """
    cipher letter -> plain letter, paired by frequency rank.
    We map the most frequent ciphertext letter to the most frequent alphabet letter
    """
    cipher_rank = sorted_by_freq({c: cipher_freqs.get(c, 0) for c in alphabet})
    plain_rank = sorted_by_freq({c: expected_freqs.get(c, 0) for c in alphabet})
    return dict(zip(cipher_rank, plain_rank))

def apply_mapping(text: str, mapping: dict) -> str:
    return "".join(mapping[c] for c in text)

def find_letter_idx(letter: str, alphabet: list) -> int:
    for idx, c in enumerate(alphabet):
        if letter == c:
            return idx

    raise RuntimeError(f"No such letter: {letter} in provided alphabet: {alphabet}")

def calc_letter_shifts(
    freqs: dict, how_many: int = 5, is_polish: bool = False
) -> list[int]:
    """Return shifts aligning the most frequent letters by rank.

    A shift is defined so that applying it to an observed letter's alphabet
    index gives the expected letter's index.
    """
    if how_many <= 0:
        return []

    alphabet = POLISH_ALPHABET if is_polish else ENGLISH_ALPHABET
    expected_freqs = POLISH_LETTER_FREQ if is_polish else ENGLISH_LETTER_FREQ
    expected_letters = list(expected_freqs.keys())

    shifts = []
    for idx, observed_letter in enumerate(freqs):
        if idx >= how_many:
            break

        observed_idx = find_letter_idx(observed_letter.upper(), alphabet)
        expected_idx = find_letter_idx(expected_letters[idx], alphabet)
        shifts.append((expected_idx - observed_idx) % len(alphabet))

    return shifts

def do_shift_on_text(
    ciphered_text: str,
    shift_value: int,
    is_polish: bool = False,
) -> str:
    alphabet = POLISH_ALPHABET if is_polish else ENGLISH_ALPHABET
    decoded_text = ""

    for c in ciphered_text:
        upper_c = c.upper()
        if upper_c not in alphabet:
            decoded_text += c
            continue

        idx = alphabet.index(upper_c)
        shifted = alphabet[(idx + shift_value) % len(alphabet)]
        decoded_text += shifted.lower() if c.islower() else shifted

    return decoded_text


