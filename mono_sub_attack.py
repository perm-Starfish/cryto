import random
import string
import re
from wordfreq import zipf_frequency
from collections import Counter
import math

# word frequency score
def wordfreq_score(text: str) -> float:
    words = re.findall(r"[a-z]+", text.lower())
    if not words:
        return -1e9

    score = 0.0
    for w in words:
        z = zipf_frequency(w, "en")
        if z > 0:
            score += z
        else:
            score -= 3.0
    return score / max(len(words), 1)

ETAOIN = "ETAOINSHRDLCUMWFGYPBVKJXQZ"

def frequency_initial_key(ciphertext: str) -> dict[str, str]:
    letters = re.findall(r"[A-Z]", ciphertext.upper())
    counts = Counter(letters)
    cipher_rank = [x for x, _ in counts.most_common()]

    for ch in string.ascii_uppercase:
        if ch not in cipher_rank:
            cipher_rank.append(ch)

    return dict(zip(cipher_rank, ETAOIN))

# bigram frequencies in English text (from norvig)
RAW_BIGRAMS = {
    "TH": 3.56, "HE": 3.07, "IN": 2.43, "ER": 2.05, "AN": 1.99,
    "RE": 1.85, "ON": 1.76, "AT": 1.49, "EN": 1.45, "ND": 1.35,
    "TI": 1.34, "ES": 1.34, "OR": 1.28, "TE": 1.20, "OF": 1.17,
    "ED": 1.17, "IS": 1.13, "IT": 1.12, "AL": 1.09, "AR": 1.07,
    "ST": 1.05, "TO": 1.04, "NT": 1.04, "NG": 0.95, "SE": 0.93,
    "HA": 0.93, "AS": 0.87, "OU": 0.87, "IO": 0.83, "LE": 0.83,
    "VE": 0.83, "CO": 0.79, "ME": 0.79, "DE": 0.76, "HI": 0.76,
    "RI": 0.73, "RO": 0.73, "IC": 0.70, "NE": 0.69, "EA": 0.69,
    "RA": 0.69, "CE": 0.65, "LI": 0.62, "CH": 0.60, "LL": 0.58,
    "BE": 0.58, "MA": 0.57, "SI": 0.55, "OM": 0.55, "UR": 0.54,
}

COMMON_BIGRAMS = {k: v / 1.5 for k, v in RAW_BIGRAMS.items()}

def bigram_score(text):
    text = re.sub('[^A-Z]', '', text.upper())
    score = 0.0

    for i in range(len(text) - 1):
        bg = text[i:i+2]
        if bg in COMMON_BIGRAMS:
            score += COMMON_BIGRAMS[bg]
        else:
            score -= 0.2
    return score


def total_score(text):
    return 0.7 * wordfreq_score(text) + 0.3 * bigram_score(text)


# decrypt
def decrypt(ciphertext, key):
    result = ""
    for c in ciphertext:
        if c.upper() in key:
            p = key[c.upper()]
            result += p if c.isupper() else p.lower()
        else:
            result += c
    return result


# key operations
def random_key():
    letters = list(string.ascii_uppercase)
    random.shuffle(letters)
    return dict(zip(string.ascii_uppercase, letters))


def swap_key(key):
    a, b = random.sample(string.ascii_uppercase, 2)
    new_key = key.copy()
    new_key[a], new_key[b] = new_key[b], new_key[a]
    return new_key


# hill climbing
def search(ciphertext, iterations=6500):
    current_key = frequency_initial_key(ciphertext)
    current_plain = decrypt(ciphertext, current_key)
    current_score = total_score(current_plain)

    best_key = current_key.copy()
    best_plain = current_plain
    best_score = current_score

    for _ in range(iterations):
        candidate_key = swap_key(current_key)
        candidate_plain = decrypt(ciphertext, candidate_key)
        candidate_score = total_score(candidate_plain)

        if candidate_score > current_score:
            current_key = candidate_key
            current_score = candidate_score
            current_plain = candidate_plain

            if candidate_score > best_score:
                best_key = candidate_key.copy()
                best_score = candidate_score
                best_plain = candidate_plain

    return best_plain, best_score


# random restart
def solve(ciphertext, restarts=80):
    results = []

    for _ in range(restarts):
        plain, score = search(ciphertext)
        results.append((score, plain))

    results.sort(reverse=True)
    return results[:10]


if __name__ == "__main__":
    cipher = input("Enter ciphertext:\n")

    results = solve(cipher)

    print("\nTop 10 candidates:\n")
    for i, (score, text) in enumerate(results, 1):
        print(f"{i}. (score={score:.2f}) {text}\n")