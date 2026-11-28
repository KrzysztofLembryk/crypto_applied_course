from manual_utils import *

DIR = "./cc1_ciphertexts/"

def get_stats(
        ciphered_text: str, 
        keep_whitespace: bool = False, 
        is_polish: bool = False
    ):
    print("######## DECODING CIPHERED TEXT ########")
    print(f"ciphered text: '{ciphered_text}'")
    print()

    alphabet = POLISH_ALPHABET if is_polish else ENGLISH_ALPHABET
    expected_letter_freqs = POLISH_LETTER_FREQ if is_polish else ENGLISH_LETTER_FREQ 
    ciphered_text = normalize_text(ciphered_text, alphabet, keep_whitespace)

    # if we keep whitespaces we want to ignore them when calculating frequencies
    ignore_whitespace = keep_whitespace
    cipher_letter_freqs = calc_letter_freqs_in_text(ciphered_text, is_polish, ignore_whitespace)

    print(f"alphabet freqs: {expected_letter_freqs}")
    print()
    print(f"letter freqs: {cipher_letter_freqs}")
    print()

    ciphered_2gram_freqs = calc_ngram_freqs_in_text(ciphered_text, 2)
    ciphered_3gram_freqs = calc_ngram_freqs_in_text(ciphered_text, 3)
    ciphered_4gram_freqs = calc_ngram_freqs_in_text(ciphered_text, 4)
    ciphered_5gram_freqs = calc_ngram_freqs_in_text(ciphered_text, 5)
    ciphered_6gram_freqs = calc_ngram_freqs_in_text(ciphered_text, 6)
    ciphered_8gram_freqs = calc_ngram_freqs_in_text(ciphered_text, 8)
    ciphered_12gram_freqs = calc_ngram_freqs_in_text(ciphered_text, 12)

    ngram_freqs = {
        2: ciphered_2gram_freqs,
        3: ciphered_3gram_freqs,
        4: ciphered_4gram_freqs,
        5: ciphered_5gram_freqs,
        6: ciphered_6gram_freqs,
        8: ciphered_8gram_freqs,
        12: ciphered_12gram_freqs,
    }

    i = 3
    print(f"{i}-gram freqs: {ngram_freqs[i]}")
    print()

    # do_atbash(ciphered_text, is_polish)
    # do_caesar(ciphered_text, cipher_letter_freqs, is_polish)
    # do_simple_mapping(ciphered_text, cipher_letter_freqs, expected_letter_freqs, alphabet)
    # do_simple_replacing(ciphered_text, mapping= {
    #     "B": "A", "F": "E", "C": "N", 
    #     "H": "I", "Z": "T", "L": "H", 
    #     "Y": "S", "N": "V", "M": "B",
    #     "S": "R", "I": "D", "U": "L",
    #     "A": "G", "R": "M", "G": "F",
    #     "W": "C", "P": "W", "E": "O",
    #     "Q": "K", "K": "X", "V": "J",
    #     "J": "U", "T": "Y"
    # })


    print("########################################")

def do_caesar(
    ciphered_text: str,
    freqs: dict,
    is_polish: bool = False
):
    shifts = calc_letter_shifts(freqs, how_many=3, is_polish=is_polish)

    print("Caesar:")
    for shift in shifts:
        decoded = do_shift_on_text(ciphered_text, shift, is_polish)
        print(f"shift={shift}, decoded: '{decoded}'")
        print()

def do_atbash(ciphered_text: str, is_polish: bool = False) -> str:
    alphabet = POLISH_ALPHABET if is_polish else ENGLISH_ALPHABET
    reversed_alphabet = alphabet[::-1]

    result = []
    for char in ciphered_text:
        upper_char = char.upper()
        if upper_char in alphabet:
            idx = alphabet.index(upper_char)
            mapped = reversed_alphabet[idx]
            result.append(mapped.lower() if char.islower() else mapped)
        else:
            result.append(char)

    decoded = "".join(result)

    print(f"atbash decoded: {decoded}")

    return decoded

def do_simple_mapping(ciphered_text: str, cipher_freqs: dict, expected_freqs: dict, alphabet: list):
    mapping = initial_cipher_to_plain_letter_mapping(
            cipher_freqs, 
            expected_freqs, 
            alphabet
        )
    decoded_text = apply_mapping(ciphered_text, mapping)

    print("Simple mapping: ")
    print(f"decoded: '{decoded_text}'")

def do_simple_replacing(ciphered_text: str, mapping: dict):

    print()
    print(f"adjacent lettters: {count_adjacent_identical_letters(ciphered_text)}")
    print()

    ciphered_text = apply_mapping(ciphered_text, mapping)

    # ciphered_text = add_spaces_every_n_chars(ciphered_text, 5)
    # ciphered_text = add_spaces_around_target_string(ciphered_text, "THERE")
    # ciphered_text = add_spaces_around_target_string(ciphered_text, "THE")
    # ciphered_text = add_spaces_around_target_string(ciphered_text, "THAT")
    # ciphered_text = add_spaces_around_target_string(ciphered_text, "AND")


    print("Simple replacing: ")
    print(f"decoded: '{ciphered_text}'")

if __name__ == "__main__":

    test_name = f"S{4}.txt"
    path = DIR + test_name
    ciphered_text = read_file(path)
    is_polish = True
    keep_whitespace = True

    get_stats(ciphered_text, keep_whitespace, is_polish)
    print("---------------------------------")

