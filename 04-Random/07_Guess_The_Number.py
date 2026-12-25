"""07 Guess Number"""
import random


def main():
    answer = random.randint(1, 100)
    while True:
        try:
            guess = int(input("Guess from 1 to 100: "))
        except ValueError:
            print("Enter a whole number.")
            continue
        if guess < answer:
            print("Higher")
        elif guess > answer:
            print("Lower")
        else:
            print("Correct!")
            return

if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nSession ended.")
    except (OSError, ValueError) as error:
        print("Stopped:", error)
