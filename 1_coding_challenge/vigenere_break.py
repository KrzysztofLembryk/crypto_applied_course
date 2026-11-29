import math, zipfile
import unicodedata
from collections import Counter, defaultdict

ENGLISH_FREQUENCIES = (
    0.0812, 0.0149, 0.0271, 0.0432, 0.1202, 0.0230, 0.0203,
    0.0592, 0.0731, 0.0010, 0.0069, 0.0398, 0.0261, 0.0695,
    0.0768, 0.0182, 0.0011, 0.0602, 0.0628, 0.0910, 0.0288,
    0.0111, 0.0209, 0.0021, 0.0211, 0.0007,
)
ENGLISH_ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
DIR = "./cc1_ciphertexts/"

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
            text = file_bytes.decode(encoding)

            texts.append(normalize_text(text, alphabet, keep_whitespace))

    corpus = "".join(texts)
    split_index = int(len(corpus) * (1 - held_out_fraction))
    if split_index == 0 or split_index == len(corpus):
        raise ValueError("Corpus is too short to split into train and held-out parts")

    main_corpus = corpus[:split_index]
    heldout_part = corpus[split_index:]

    return main_corpus, heldout_part

def read_file(path: str) -> str:
    with open(path, "r", encoding="utf-8") as file:
        return "".join(line for line in file if not line.startswith("#"))

def normalize_text(
    text: str,
    alphabet: list[str],
    keep_whitespace: bool = False,
) -> str:
    # combines letter and accent into one character, so i.e. polish 'ą' won't be 
    # stored as two characters, which would make operating on them harder
    text = unicodedata.normalize("NFC", text).upper()
    allowed = set(alphabet)

    result = []
    for char in text:
        if char in allowed:
            result.append(char)
        elif keep_whitespace and char.isspace():
            result.append(char)

    return "".join(result)

def build_4grams(corpus, whitespaces_present: bool = False):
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

def kasiski(text, min_key_len=3, max_key=20, alphabet=ENGLISH_ALPHABET):
    text = normalize_text(text, list(alphabet))
    text_len = len(text)

    # We find repeated sequences, for each length
    repeats_by_len = {}
    for k in range(min_key_len, len(text) // 2 + 1):
        positions = defaultdict(list)

        for i in range(text_len - k + 1):
            positions[text[i:i + k]].append(i)

        repeated = {word: pos for word, pos in positions.items() if len(pos) > 1}
        if not repeated:
            # no repeat of length k, so no longer exists either
            break  
        repeats_by_len[k] = repeated

    # Now we go through repeats, longest first, and collect distances and votes
    covered = set() 
    votes = Counter()
    for k in sorted(repeats_by_len, reverse=True):             
        for word, pos in repeats_by_len[k].items():

            # we skip sub-repeats of a longer repeat
            if all(i in covered and i + k - 1 in covered for i in pos):
                continue

            covered.update(j for i in pos for j in range(i, i + k))

            # distances between consecutive occurrences, ignoring overlaps
            dists = [b - a for a, b in zip(pos, pos[1:]) if b - a >= k]  

            # every factor of a distance is a candidate key length
            for d in dists:
                for f in range(2, max_key + 1):
                    if d % f == 0:
                        votes[f] += 1

    return votes

def index_of_coincidence(
    ciphered_text: str,
    alphabet: str = ENGLISH_ALPHABET,
) -> float:
    letters = [char for char in ciphered_text if char in alphabet]
    text_length = len(letters)

    if text_length < 2:
        raise ValueError("At least two letters are required")

    letter_counts = Counter(letters)
    matching_pairs = 0

    for count in letter_counts.values():
        pairs_for_this_letter = count * (count - 1)
        matching_pairs += pairs_for_this_letter

    total_possible_pairs = text_length * (text_length - 1)
    ioc = matching_pairs / total_possible_pairs

    return ioc

def friedman_estimate_key_len(
    ciphered_text: str,
    alphabet: str = ENGLISH_ALPHABET,
) -> float:
    observed_ic = index_of_coincidence(ciphered_text, alphabet)
    english_ic = 0.067
    random_ic = 1 / len(alphabet)

    denominator = observed_ic - random_ic
    if denominator == 0:
        raise ValueError("Cannot estimate key length from this IC")

    return (english_ic - random_ic) / denominator

def mean_column_ioc_by_key_length(
    ciphered_text: str,
    max_key_length: int = 20,
    alphabet: str = ENGLISH_ALPHABET,
) -> dict[int, float | None]:
    letters = normalize_text(ciphered_text, list(alphabet))
    mean_ics = {}

    for key_length in range(1, max_key_length + 1):
        columns = [
            letters[position::key_length] # we take every key_len character
            for position in range(key_length)
        ]

        # IC needs at least two letters per column
        if any(len(column) < 2 for column in columns):
            mean_ics[key_length] = None
            continue

        column_ics = [
            index_of_coincidence(column, alphabet)
            for column in columns
        ]
        mean_ics[key_length] = sum(column_ics) / len(column_ics)

    return mean_ics

def chi_square_score(text: str, shift: int) -> float:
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
        best_score = chi_square_score(column, best_shift)

        # We do every caesar shift and take one with best score
        for shift in range(1, 26):
            score = chi_square_score(column, shift)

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

def hill_climb_vigenere(
    ciphered_text: str,
    initial_key: str,
    quadgram_log_probs: dict[str, float],
    unseen_log_prob: float,
) -> tuple[str, str, float]:

    ciphered_text = normalize_text(ciphered_text, list(ENGLISH_ALPHABET))
    key = list(normalize_text(initial_key, list(ENGLISH_ALPHABET)))

    if not key:
        raise ValueError("initial_key must contain at least one English letter")
    if len(ciphered_text) < 4:
        raise ValueError("At least four ciphertext letters are needed to score 4-grams")

    plaintext = decrypt_vigenere(ciphered_text, "".join(key))
    best_score = score_4grams(plaintext, quadgram_log_probs, unseen_log_prob)

    improved = True
    while improved:
        improved = False

        for position in range(len(key)):
            best_letter = key[position]
            position_best_score = best_score
            position_best_plaintext = plaintext

            for candidate_letter in ENGLISH_ALPHABET:
                if candidate_letter == key[position]:
                    continue

                trial_key = key.copy()
                trial_key[position] = candidate_letter
                trial_plaintext = decrypt_vigenere(ciphered_text, "".join(trial_key))
                trial_score = score_4grams(
                    trial_plaintext,
                    quadgram_log_probs,
                    unseen_log_prob,
                )

                if trial_score > position_best_score:
                    best_letter = candidate_letter
                    position_best_score = trial_score
                    position_best_plaintext = trial_plaintext

            if best_letter != key[position]:
                key[position] = best_letter
                best_score = position_best_score
                plaintext = position_best_plaintext
                improved = True

    return "".join(key), plaintext, best_score

def shortest_repeating_key(key: str) -> str:
    # We check if given key is of form (XYZ)*, i.e. key 'CATCAT' can be shortened
    # to key 'CAT'
    for candidate_key_len in range(1, len(key) + 1):
        if len(key) % candidate_key_len == 0:
            short_key = key[:candidate_key_len]
            if short_key * (len(key) // candidate_key_len) == key:
                return short_key
    return key

def break_vigenere_pipeline(
    ciphered_text: str,
    quadgram_log_probs: dict[str, float],
    unseen_quadgram_log_prob: float,
    max_key_length: int = 20,
    score_tolerance: float = 0.01,
) -> tuple[str, str, float]:

    ciphertext = normalize_text(ciphered_text, list(ENGLISH_ALPHABET))
    if len(ciphertext) < 4:
        raise ValueError("At least four ciphertext letters are needed")
    if max_key_length < 1:
        raise ValueError("max_key_length must be positive")

    ciphertext_ioc = index_of_coincidence(ciphertext)
    friedman_estimate = friedman_estimate_key_len(ciphertext)
    factor_votes = kasiski(ciphertext, max_key= max_key_length)
    mean_column_ics = mean_column_ioc_by_key_length(
        ciphertext,
        max_key_length=min(max_key_length, len(ciphertext) // 2),
    )

    print(f"Ciphertext IC: {ciphertext_ioc:.4f}")
    print(f"Friedman key-len estimate: {friedman_estimate:.2f}")
    print(f"Kasiski factor votes: {factor_votes.most_common()}")
    print("Mean column IC by key len:")
    for period, mean_ic in mean_column_ics.items():
        print(f"  {period}: {mean_ic:.4f}")

    results = []
    largest_period = min(max_key_length, len(ciphertext))

    for period in range(1, largest_period + 1):
        initial_key = recover_vigenere_key(ciphertext, period)
        print(f"{period} period - chi-squared seed key: {initial_key}")
        key, plaintext, _ = hill_climb_vigenere(
            ciphertext,
            initial_key,
            quadgram_log_probs,
            unseen_quadgram_log_prob,
        )

        # A longer key may just repeat the shorter key.
        key = shortest_repeating_key(key)
        plaintext = decrypt_vigenere(ciphertext, key)
        fourgrams_score = score_4grams(
            plaintext,
            quadgram_log_probs,
            unseen_quadgram_log_prob,
        )
        mean_score = fourgrams_score / (len(plaintext) - 3)
        results.append((key, plaintext, fourgrams_score, mean_score))

    best_mean_score = max(result[3] for result in results)

    # Among equally good plaintexts (good meaning within score_tolerance around 
    # best_mean_score,), we prefer the shortest key len 
    eligible_results = [
        result
        for result in results
        if result[3] >= best_mean_score - score_tolerance
    ]
    best_key, best_plaintext, best_fitness, _ = min(
        eligible_results,
        key=lambda result: (len(result[0]), -result[3]),
    )

    print("Best candidates (key, mean 4-gram score):")
    for key, _, _, mean_score in sorted(
        results,
        key=lambda result: result[3],
        reverse=True,
    )[:5]:
        print(f"  {key}: {mean_score:.4f}")

    return best_key, best_plaintext, best_fitness

def main():

    corpus, _ = load_corpus(
        "./corpuses/gutenberg.zip",
        list(ENGLISH_ALPHABET),
        encoding="latin-1",
    )
    fourgrams_probs, unseen_prob = build_4grams(corpus)

    for i in range(1, 5):
        print(f"############ V{i} ############")

        ciphered_text = read_file(DIR + f"V{i}.txt")
        key, plaintext, fitness = break_vigenere_pipeline(
            ciphered_text,
            fourgrams_probs,
            unseen_prob,
        )

        print("Selected key:", key)
        print("Plaintext:", plaintext)
        print("4-gram score:", fitness)
        print()



if __name__ == "__main__":
    main()