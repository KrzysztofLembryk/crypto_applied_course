from utils import (read_file, normalize_text, calc_letter_freqs_in_text, calc_letter_shifts, do_shift_on_text, initial_cipher_to_plain_letter_mapping, apply_mapping, POLISH_ALPHABET, ENGLISH_ALPHABET, POLISH_LETTER_FREQ, ENGLISH_LETTER_FREQ)

DIR = "./cc1_ciphertexts/"

def decode(ciphered_text: str, is_polish: bool = False):
    alphabet = POLISH_ALPHABET if is_polish else ENGLISH_ALPHABET
    expected_freqs = POLISH_LETTER_FREQ if is_polish else ENGLISH_LETTER_FREQ 

    ciphered_text = normalize_text(ciphered_text, alphabet)
    cipher_freqs = calc_letter_freqs_in_text(ciphered_text, is_polish)
    mapping = initial_cipher_to_plain_letter_mapping(
            cipher_freqs, 
            expected_freqs, 
            alphabet
        )
    decoded_text = apply_mapping(ciphered_text, mapping)
    print(f"decoded: {decoded_text}")
    print("---------------------------------------------")

    # shifts = calc_letter_shifts(frequencies, how_many=5, is_polish=is_polish)

    # for shift in shifts:
    #     print(f"shift: {shift}")
    #     decoded_text = do_shift_on_text(ciphered_text, shift, is_polish)
    #     print(f"decoded_text: {decoded_text}")
    #     print()


"""
    Si.txt files
        - monoalphabetic substitutions
    Idea of solution:
        1) Check Caeser cypher - find 5 most frequent letters, and calculate their shifts - didn't work
        2) Try Atbash - didn't work
        3) Do a mapping based on frequencies - didn't work
        4) Based on highest one/two/three frequencies make a mapping for 
        one/two/three letters, then check groups of two letters?

"""

if __name__ == "__main__":

    for i in range(1, 5):
        test_name = f"S{i}.txt"
        path = DIR + test_name
        ciphered_text = read_file(path)
        is_polish = False

        if i == 4:
            is_polish = True

        decode(ciphered_text, is_polish)
        print("---------------------------------")

