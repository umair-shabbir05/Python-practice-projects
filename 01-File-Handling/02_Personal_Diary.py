"""02 Personal Diary"""
from pathlib import Path
from datetime import date


def ask(label):
    while True:
        value = input(label + ": ").strip()
        if value:
            return value
        print("Please enter a value.")


def main():
    diary = Path(__file__).with_suffix(".txt")
    while True:
        choice = input("1 Write note   2 Read notes   0 Exit: ")
        if choice == "0":
            return
        if choice == "1":
            note = ask("Today's note")
            with diary.open("a", encoding="utf-8") as file:
                file.write(f"{date.today()} | {note}\n")
            print("Saved.")
        elif choice == "2":
            print(diary.read_text(encoding="utf-8") if diary.exists() else "No notes yet.")

if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nSession ended.")
    except (OSError, ValueError) as error:
        print("Stopped:", error)
