"""An entropy-based Wordle solver. Scores each candidate guess by the expected
information (bits) it reveals, then picks the highest-entropy guess."""
import math
from collections import Counter

def feedback(guess, answer):
    """Return a 5-char pattern: 'g'=green, 'y'=yellow, 'b'=black."""
    res = ["b"]*5
    counts = Counter(answer)
    for i in range(5):
        if guess[i] == answer[i]:
            res[i] = "g"; counts[guess[i]] -= 1
    for i in range(5):
        if res[i] == "b" and counts.get(guess[i], 0) > 0:
            res[i] = "y"; counts[guess[i]] -= 1
    return "".join(res)

def entropy(guess, candidates):
    buckets = Counter(feedback(guess, ans) for ans in candidates)
    total = len(candidates); h = 0.0
    for cnt in buckets.values():
        p = cnt / total
        h -= p * math.log2(p)
    return h

def best_guess(candidates, guess_pool=None):
    pool = guess_pool or candidates
    return max(pool, key=lambda g: entropy(g, candidates))

def filter_candidates(candidates, guess, pattern):
    return [w for w in candidates if feedback(guess, w) == pattern]

def solve(answer, words, max_turns=6):
    candidates = list(words); guesses = []
    for _ in range(max_turns):
        g = best_guess(candidates, words if len(guesses) == 0 else candidates)
        guesses.append(g)
        if g == answer:
            return guesses
        candidates = filter_candidates(candidates, g, feedback(g, answer))
    return guesses
