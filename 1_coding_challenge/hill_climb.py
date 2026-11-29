import math, random, re, string, zipfile, sys
from collections import Counter
from manual_utils import read_file, normalize_text
from manual_utils import (
    POLISH_LETTER_FREQ,
    read_file,
    normalize_text,
)
from io import BytesIO
from pypdf import PdfReader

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

def load_corpus(
        zip_path, 
        alphabet, 
        encoding="utf-8", 
        keep_whitespace: bool = False,
        held_out_fraction: float = 0.2
    ) -> tuple[str, str]:

    if held_out_fraction <= 0.0 or held_out_fraction >= 1.0:
        raise ValueError("Invalid value of heldout fraction")
    texts = []

    with zipfile.ZipFile(zip_path) as archive:
        for name in archive.namelist():
            if name.endswith("/"):
                continue

            file_bytes = archive.read(name)

            if name.lower().endswith(".pdf"):
                reader = PdfReader(BytesIO(file_bytes))
                extracted_text = "".join(
                    page.extract_text() or ""
                    for page in reader.pages
                )

                if not extracted_text.strip():
                    raise ValueError(
                        f"No extractable text found in PDF {name!r}")

                text = extracted_text
            else:
                text = file_bytes.decode(encoding)

            texts.append(normalize_text(text, alphabet, keep_whitespace))

    corpus = "".join(texts)
    split_index = int(len(corpus) * (1 - held_out_fraction))
    if split_index == 0 or split_index == len(corpus):
        raise ValueError("Corpus is too short to split into train and held-out parts")

    main_corpus = corpus[:split_index]
    heldout_part = corpus[split_index:]

    return main_corpus, heldout_part

def count_4grams(text: str, whitespaces_present: bool = False):
    chunks = corpus.split() if whitespaces_present else [corpus]
    counts = Counter(
        chunk[i:i + 4]
        for chunk in chunks
        for i in range(len(chunk) - 3)
    )
    total = sum(counts.values())
    return total

def build_4grams(corpus, whitespaces_present: bool = False):
    # Because S3 and S4 had spaces and simple 4grams on concatenated text didn't 
    # entirely work, we must take spaces into consideration, so if they are present
    # we split our text based on them and create 4grams only on chunkks
    chunks = corpus.split() if whitespaces_present else [corpus]
    counts = Counter(
        chunk[i:i + 4]
        for chunk in chunks
        for i in range(len(chunk) - 3)
    )
    total = sum(counts.values())
    # we take log probabilites for all 4grams cause if we were to multiply 
    # probabilities we would get really small values
    log_probs = {
        four_gram: math.log10(count / total) 
        for four_gram, count in counts.items()
    }
    # for unseen fourgrams we also must set a probability
    unseen_4gram_log_prob = math.log10(0.01 / total)
    return log_probs, unseen_4gram_log_prob

def score_4grams(text, log_probs, floor, whitespaces_present=False) -> float:
    # We sum up all log probs of 4grams present in text 
    chunks = text.split() if whitespaces_present else [text]

    return sum(
        log_probs.get(chunk[i:i + 4], floor)
        for chunk in chunks
        for i in range(len(chunk) - 3)
    )

def build_words(corpus):
    # If we use this function we expect our corpus whitespaces were not removed
    counts = Counter(corpus.split())
    total = sum(counts.values())
    if total == 0:
        raise ValueError("Corpus contains no words")

    word_log_probs = {
        word: math.log10(count / total)
        for word, count in counts.items()
    }
    unseen_word_log_prob = math.log10(0.1 / total)
    return word_log_probs, unseen_word_log_prob

def score_words(text, word_log_probs, unseen_word_log_prob) -> float:
    words = text.split()

    return sum(
        word_log_probs.get(word, unseen_word_log_prob)
        for word in words
    )

def score(
        text, 
        four_gram_probs, 
        unseen_4gram_prob, 
        word_probs = None, 
        unseen_word_prob = None,
        whitespaces_present=False,
        word_weight=0.2,
    ) -> float:
    if whitespaces_present:
        four_gram_score = score_4grams(text, four_gram_probs, unseen_4gram_prob, whitespaces_present)
        word_score = score_words(text, word_probs, unseen_word_prob)
        # word scores must only help, not dominate our score, thus we apply weight
        # to them
        return four_gram_score + word_score * word_weight
    else:
        return score_4grams(text, four_gram_probs, unseen_4gram_prob, whitespaces_present)

def decrypt(ciphered_text, mapping, alphabet) -> str:
    # mapping[i] = plaintext letter for cipher letter A[i]
    mapping = "".join(mapping)
    return ciphered_text.translate(str.maketrans(alphabet, mapping))

def initial_mapping(ciphered_text, alphabet, letters_order) -> str:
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

    # This way, since we iterate over alphabet, if some letters are not present in 
    # our cipher, they will have lowest ranks, and we will create some mapping for 
    # them during our algorithm, this way we can easily solve marking not present 
    # letters with '?' 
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
    fourgram_probs,
    unseen_4gram_prob,
    alphabet,
    alphabet_letters_order,
    restarts=20,
    max_failed_mapping_changes=2500,
    seed=None,
    whitespaces_present=False,
    word_log_probs = None,
    unseen_word_log_prob = None
) -> tuple[str, float]:
    rng = random.Random(seed)
    best_mapping, best_score = None, -1e18

    for restart in range(restarts):
        if restart == 0:
            mapping = list(initial_mapping(ciphered_text, alphabet, alphabet_letters_order))
        else:
            mapping = rng.sample(alphabet, len(alphabet))

        # if whitespaces present we want to include word scoring on top of 4grams
        if whitespaces_present:
            current_score = score(
                decrypt(ciphered_text, mapping, alphabet),
                fourgram_probs,
                unseen_4gram_prob,
                word_probs=word_log_probs,
                unseen_word_prob=unseen_word_log_prob,
                whitespaces_present=whitespaces_present
            )
        else:
            current_score = score(
                decrypt(ciphered_text, mapping, alphabet),
                fourgram_probs,
                unseen_4gram_prob,
            )

        failed_changes = 0

        while failed_changes < max_failed_mapping_changes:
            # we randomly switch characters in our mapping and check the score
            i, j = rng.sample(range(len(alphabet)), 2)
            mapping[i], mapping[j] = mapping[j], mapping[i]

            if whitespaces_present:
                new_score = score(
                    decrypt(ciphered_text, mapping, alphabet),
                    fourgram_probs,
                    unseen_4gram_prob,
                    word_probs=word_log_probs,
                    unseen_word_prob=unseen_word_log_prob,
                    whitespaces_present=whitespaces_present
                )
            else:
                new_score = score(
                    decrypt(ciphered_text, mapping, alphabet),
                    fourgram_probs,
                    unseen_4gram_prob,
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

    if best_mapping is None:
            raise ValueError("restarts must be at least 1")

    return best_mapping, best_score

def do_the_solving(
        corpus, 
        alphabet, 
        alphabet_lettters_order, 
        normalized_ciphered_text, 
        whitespaces_present
        ):

    fourgrams_probs, unseen_4gram_prob = build_4grams(corpus, whitespaces_present)

    if whitespaces_present:
        word_probs, unseen_word_prob = build_words(corpus)
        key, score_val = hill_climb(
            normalized_ciphered_text, 
            fourgrams_probs, 
            unseen_4gram_prob, 
            alphabet,
            alphabet_lettters_order,
            seed=1,
            whitespaces_present=whitespaces_present,
            word_log_probs=word_probs,
            unseen_word_log_prob=unseen_word_prob 
            )
    else:
        key, score_val = hill_climb(
            normalized_ciphered_text, 
            fourgrams_probs, 
            unseen_4gram_prob, 
            alphabet,
            alphabet_lettters_order,
            seed=1
            )

    used_cipher_letters = set(normalized_ciphered_text) & set(alphabet)
    displayed_key = "".join(
        plain_letter if cipher_letter in used_cipher_letters else "?"
        for cipher_letter, plain_letter in zip(alphabet, key)
    )

    
    decrypted = decrypt(ciphered_text, key, alphabet)

    print(f"cipher: {alphabet}\nplain:  {displayed_key}")
    print(f"score value: {score_val}")
    print(f"mean 4gram score value: {score_val / count_4grams(decrypted, whitespaces_present)}")
    print(f"{decrypted}")

def how_much_ciphertext_is_enough(
    training_text,
    heldout_text,
    alphabet,
    letters_order,
    sample_sizes=(50, 100, 150, 200, 300),
    trials=20,
    restarts=20,
    seed=1,
) -> dict[int, tuple[float, float]]:
    if trials <= 0:
        raise ValueError("trials must be positive")

    if len(heldout_text) < max(sample_sizes):
        raise ValueError(
            f"Heldout text has {len(heldout_text)} letters; "
            f"we need at least {max(sample_sizes)}"
        )

    fourgram_probs, unseen_4gram_prob = build_4grams(training_text)
    rng = random.Random(seed)
    results = {}

    for sample_size in sample_sizes:
        accuracies = []

        for _ in range(trials):
            start = rng.randrange(len(heldout_text) - sample_size + 1)
            plaintext = heldout_text[start:start + sample_size]

            # mapping maps each cipher letter to its plaintext letter.
            mapping = rng.sample(alphabet, len(alphabet))
            plaintext_to_cipher = {
                plain_letter: cipher_letter
                for cipher_letter, plain_letter in zip(alphabet, mapping)
            }
            ciphered_text = plaintext.translate(
                str.maketrans(plaintext_to_cipher)
            )

            recovered_mapping, _ = hill_climb(
                ciphered_text,
                fourgram_probs,
                unseen_4gram_prob,
                alphabet,
                letters_order,
                restarts=restarts,
                seed=rng.randrange(2**32),
            )
            decrypted = decrypt(ciphered_text, recovered_mapping, alphabet)
            accuracy = sum(
                actual == recovered
                for actual, recovered in zip(plaintext, decrypted)
            ) / sample_size

            accuracies.append(accuracy)

        mean_accuracy = sum(accuracies) / trials
        fraction_at_least_95 = sum(
            accuracy >= 0.95 for accuracy in accuracies
        ) / trials
        results[sample_size] = (mean_accuracy, fraction_at_least_95)

        print(
            f"N={sample_size}: mean accuracy={mean_accuracy:.3f}, "
            f"{fraction_at_least_95:.1%} of trials had accuracy >=95% "
        )

    print()
    return results

if __name__ == "__main__":

    DIR = "./cc1_ciphertexts/"

    for i in range(1,5):
        is_polish = False
        whitespaces_present = False

        file_path = DIR + f"S{i}.txt"
        corpus_path = "./corpuses/gutenberg.zip"


        if i == 3:
            whitespaces_present = True
        if i == 4:
            corpus_path = "./corpuses/polski_korpus.zip"
            is_polish = True

        corpus_encoding = "utf-8" if is_polish else "latin-1"
        alphabet = POLISH_ALPHABET if is_polish else ENGLISH_ALPHABET
        letters_order = ( POLISH_LETTERS_BY_MOST_FREQ if is_polish 
                            else ENGLISH_LETTERS_BY_MOST_FREQ
                        )

        ciphered_text = read_file(file_path)
        normalized_ciphered_text = normalize_text(
            ciphered_text, 
            list(alphabet), 
            keep_whitespace=whitespaces_present
        )

        corpus, heldout = load_corpus(
            corpus_path, 
            alphabet, 
            corpus_encoding, 
            keep_whitespace=whitespaces_present
        )

        if i == 1:
            how_much_ciphertext_is_enough(
                training_text=corpus,
                heldout_text=heldout,
                alphabet=alphabet,
                letters_order=letters_order
            )

        do_the_solving(
            corpus=corpus,
            alphabet=alphabet,
            alphabet_lettters_order=letters_order,
            normalized_ciphered_text=normalized_ciphered_text,
            whitespaces_present=whitespaces_present
        )
