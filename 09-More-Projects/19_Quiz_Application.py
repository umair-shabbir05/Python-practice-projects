"""19 Quiz"""
import random


def main():
    questions = [
        ("Which file mode appends text?", "a"),
        ("Which module provides Path?", "pathlib"),
        ("Which keyword catches an exception?", "except"),
        ("Which JSON function reads from an open file?", "load"),
        ("What does 7 // 2 return?", "3")
    ]
    random.shuffle(questions)
    score = 0
    for question, answer in questions:
        if input(question + " ").strip().lower() == answer:
            score += 1
            print("Correct!")
        else:
            print("Answer:", answer)
    print(f"Score: {score}/{len(questions)}")

if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nSession ended.")
    except (OSError, ValueError) as error:
        print("Stopped:", error)
