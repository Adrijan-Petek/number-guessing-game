import random

def play_game():
    number = random.randint(1, 100)
    attempts = 0
    print("🎲 Welcome to the Number Guessing Game!")
    print("I'm thinking of a number between 1 and 100...")

    while True:
        guess = input("Enter your guess (or 'q' to quit): ")
        if guess.lower() == 'q':
            print("Goodbye 👋")
            break

        try:
            guess = int(guess)
        except ValueError:
            print("⚠️ Please enter a valid number!")
            continue

        attempts += 1
        if guess < number:
            print("Too low ⬇️")
        elif guess > number:
            print("Too high ⬆️")
        else:
            print(f"🎉 Correct! The number was {number}.")
            print(f"You found it in {attempts} attempts.")
            break

if __name__ == "__main__":
    play_game()
