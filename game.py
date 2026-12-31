"""Number guessing game."""
import random

LOWEST, HIGHEST, MAX_ATTEMPTS = 1, 20, 5


def play_guessing_game(name):
    """Play one round. Only valid guesses use up an attempt."""
    secret = random.randint(LOWEST, HIGHEST)
    print(f"Assistant: I'm thinking of a number from {LOWEST} to {HIGHEST}. "
          f"You have {MAX_ATTEMPTS} tries. Type 'quit' to stop the game.")
    attempts = 0
    while attempts < MAX_ATTEMPTS:
        entry = input("Your guess: ").strip().lower()
        if entry == "quit":
            print("Assistant: Game stopped.")
            return
        try:
            guess = int(entry)
        except ValueError:
            print("Assistant: Please type a whole number.")
            continue
        if not LOWEST <= guess <= HIGHEST:
            print(f"Assistant: Stay between {LOWEST} and {HIGHEST}.")
            continue
        attempts += 1
        if guess == secret:
            print(f"Assistant: Correct, {name}! You got it in {attempts}.")
            return
        print("Assistant: Higher!" if guess < secret else "Assistant: Lower!")
    print(f"Assistant: Out of tries. The number was {secret}.")
