from .solver import solve, best_guess
from .words import WORDS
def main():
    print("Best opening guess by entropy:", best_guess(WORDS))
    answer = "trick"
    guesses = solve(answer, WORDS)
    print(f"Solving for {answer!r}: {guesses}  ({len(guesses)} turns)")
if __name__ == "__main__":
    main()
