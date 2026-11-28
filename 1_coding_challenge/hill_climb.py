import math, random, re, string, zipfile, sys
from collections import Counter
from manual_utils import read_file, normalize_text

ENGLISH_ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
ENGLISH_LETTERS_BY_MOST_FREQ = "ETAOINSHRDLCUMWFGYPBVKJXQZ"

def load_corpus(zip_path):
    """
    We concatenate all text from a zip, we keep only letters and make them uppercase."""
    out = []
    with zipfile.ZipFile(zip_path) as z:
        for n in z.namelist():
            if n.endswith("/"): continue
            out.append(re.sub(r"[^A-Z]", "", z.read(n).decode("latin-1").upper()))
    return "".join(out)

def build_4grams(corpus):
    counts = Counter(corpus[i:i+4] for i in range(len(corpus) - 3))
    total = sum(counts.values())
    # we take log probabilites for all 4grams cause if we were to multiply 
    # probabilities we would get really small values
    log_probs = {four_gram: math.log10(c / total) for four_gram, c in counts.items()}
    # for unseen fourgrams we also must set a probability
    floor = math.log10(0.01 / total)
    return log_probs, floor

def score(text, log_probs, floor):
    # We sum up all log probs of 4grams present in text 
    return sum(log_probs.get(text[i:i+4], floor) for i in range(len(text) - 3))

def decrypt(ciphered_text, mapping):   
    # mapping[i] = plaintext letter for cipher letter A[i]
    # mapping = "".join(mapping)
    return ciphered_text.translate(str.maketrans(ENGLISH_ALPHABET, mapping))

def initial_mapping(
    ciphered_text,
    letters_order=ENGLISH_LETTERS_BY_MOST_FREQ,
):
    # We create a mapping in which most frequent letter in ciphered text is mapped
    # to the most frequent letter in english alphabet. 
    # But returned mapping is in alphabetic order, so mapping[0] = x says that
    # ciphered letter 'A' is mapped to x
    letter_counts = {}

    for letter in ciphered_text:
        letter_counts[letter] = letter_counts.get(letter, 0) + 1

    # we sort from most frequent to least
    sorted_cipher_letters = sorted(
        letter_counts,
        key=lambda x: letter_counts[x],
        reverse=True
    )

    for letter in ENGLISH_ALPHABET:
        if letter not in sorted_cipher_letters:
            sorted_cipher_letters.append(letter)

    mapping = [""] * len(ENGLISH_ALPHABET)

    for cipher_letter, plain_letter in zip(sorted_cipher_letters, letters_order):
        cipher_index = ENGLISH_ALPHABET.index(cipher_letter)
        mapping[cipher_index] = plain_letter

    return "".join(mapping)

def hill_climb(
        ciphered_text, 
        fourgram_log_probs, 
        floor, 
        restarts=20, 
        max_failed_mapping_changes=2500, 
        seed=None
    ):
    rng = random.Random(seed)
    best_mapping, best_score = None, -1e18

    for r in range(restarts):

        mapping = list(initial_mapping(ciphered_text)) if r == 0 \
            else rng.sample(ENGLISH_ALPHABET, 26)

        curr_score = score(decrypt(ciphered_text, "".join(mapping)), fourgram_log_probs, floor)
        n_failed_mappings = 0

        while n_failed_mappings < max_failed_mapping_changes:
            i, j = rng.sample(range(26), 2)
            # we randomly switch characters in our mapping and check the score
            mapping[i], mapping[j] = mapping[j], mapping[i]
            new_score = score(decrypt(ciphered_text, "".join(mapping)), fourgram_log_probs, floor)

            if new_score > curr_score:
                # if new score is better, we update the curr_score and don't undo the
                # mapping change
                curr_score, n_failed_mappings = new_score, 0
            else:
                # we undo the random change since we got worse score
                mapping[i], mapping[j] = mapping[j], mapping[i]   
                n_failed_mappings += 1

        if curr_score > best_score:
            best_score, best_mapping = curr_score, "".join(mapping)

    return best_mapping, best_score


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print(f"Usage: ./hill_climb 'path_to_ciphered_text' 'path_to_zip_file'")
        exit()

    ciphered_text = read_file(sys.argv[1])
    ciphered_text = normalize_text(ciphered_text, alphabet=list(ENGLISH_ALPHABET))

    # requires to pass path to the zip file with some english books/texts
    logp, floor = build_4grams(load_corpus(sys.argv[2]))

    key, sc = hill_climb(ciphered_text, logp, floor, seed=1)

    print("key (cipher A..Z -> plain):", key)
    print(decrypt(ciphered_text, key))