from src.solver import feedback, solve
from src.words import WORDS

def test_feedback_patterns():
    assert feedback("crane", "crane") == "ggggg"
    assert feedback("crane", "nacre")[0] in "yb"
    assert feedback("aaabb", "abcde")[0] == "g"

def test_solves_each_word():
    for ans in WORDS:
        guesses = solve(ans, WORDS)
        assert guesses[-1] == ans
        assert len(guesses) <= 6
