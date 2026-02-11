"""
projekt_2.py: druhý projekt do Engeto Online Python Akademie

author: Karolína Hřivnáč Rycková
email: karolihrivnac@gmail.com
"""
import random
import time
from typing import List, Tuple

LENGTH = 4
SEP = "-" * 47

def intro() -> None:
    """Print the required intro text."""
    print("Hi there!")
    print(SEP)
    print(f"I've generated a random {LENGTH} digit number for you.")
    print("Let's play a bulls and cows game.")
    print(SEP)
    print("Enter a number:")
    print(SEP)

def generate_secret(length: int = LENGTH) -> str:
    """Generate a secret number as a string with unique digits and no leading zero."""
    first = str(random.choice(range(1, 10)))
    remaining_pool = [str(d) for d in range(10) if str(d) != first]
    rest = random.sample(remaining_pool, k=length - 1)
    return first + "".join(rest)

def validate_guess(guess: str, length: int = LENGTH) -> Tuple[bool, str]:
    """Validate user's guess and return (is_valid, error_message)."""
    issues: List[str] = []
    if len(guess) != length:
        issues.append(f"- Must be exactly {length} digits long.")
    if not guess.isdigit():
        issues.append("- Must contain digits only.")
    if guess.startswith("0"):
        issues.append("- Must not start with zero.")
    if len(set(guess)) != len(guess):
        issues.append("- Must not contain duplicate digits.")

    if issues:
        return False, "Invalid input:\n" + "\n".join(issues)
    return True, ""


def count_bulls_cows(secret: str, guess: str) -> Tuple[int, int]:
    """Return (bulls, cows). Cows exclude bulls."""
    bulls = sum(s == g for s, g in zip(secret, guess))
    cows = sum(g in secret for g in guess) - bulls
    return bulls, cows

def word(n: int, singular: str, plural: str) -> str:
    """Choose singular/plural word form based on n."""
    return singular if n == 1 else plural

def play_round() -> Tuple[int, float]:
    """Play one round; return (attempts, elapsed_seconds)."""
    secret = generate_secret()
    attempts = 0
    start = time.time()

    while True:
        raw = input(">>> ").strip()
        ok, msg = validate_guess(raw)
        if not ok:
            print(msg)
            print(SEP)
            continue

        attempts += 1
        bulls, cows = count_bulls_cows(secret, raw)

        if bulls == LENGTH:
            elapsed = time.time() - start
            print("Correct, you've guessed the right number")
            print(f"in {attempts} guesses!")
            print(SEP)
            print("That's amazing!")
            return attempts, elapsed

        print(f"{bulls} {word(bulls, 'bull', 'bulls')}, {cows} {word(cows, 'cow', 'cows')}")
        print(SEP)

def main() -> None:
    """Run the game with optional replay and basic statistics."""
    stats_attempts: List[int] = []
    stats_times: List[float] = []

    while True:
        intro()
        attempts, elapsed = play_round()
        stats_attempts.append(attempts)
        stats_times.append(elapsed)

        print(f"Time: {elapsed:.1f} seconds")
        print(f"Games played: {len(stats_attempts)} | Best guesses: {min(stats_attempts)}")
        print(SEP)
        again = input("Play again? (y/n): ").strip().lower()
        if again != "y":
            break
        print(SEP)

if __name__ == "__main__":
    main()
