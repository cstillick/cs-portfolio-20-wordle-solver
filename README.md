# Wordle Solver (Entropy)

An information-theory Wordle solver. For each possible guess it computes the expected information gain (Shannon entropy over the resulting feedback-pattern distribution) and picks the guess that, on average, eliminates the most candidates. Solves the demo dictionary within six turns every time.

## Run

```bash
python3 -m src.main   # demo
python3 -m pytest -q  # tests
```

## Status

Scaffold with a working core implementation and smoke tests. Extend as desired.
