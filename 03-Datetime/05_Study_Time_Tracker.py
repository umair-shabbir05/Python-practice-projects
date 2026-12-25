"""05 Study Timer"""
from datetime import datetime, timedelta
from time import monotonic
from pathlib import Path


def ask(label):
    while True:
        value = input(label + ": ").strip()
        if value:
            return value
        print("Please enter a value.")


def main():
    log = Path(__file__).with_suffix(".txt")
    while True:
        choice = input("1 Start session   2 History   0 Exit: ")
        if choice == "0":
            return
        if choice == "2":
            print(log.read_text(encoding="utf-8") if log.exists() else "No sessions.")
        elif choice == "1":
            subject = ask("Subject")
            input("Press Enter to start.")
            start = datetime.now()
            timer = monotonic()
            input("Studying... Press Enter to stop.")
            duration = timedelta(seconds=round(monotonic() - timer))
            line = f"{start:%Y-%m-%d %H:%M:%S} | {subject} | {duration}"
            with log.open("a", encoding="utf-8") as file:
                file.write(line + "\n")
            print(line)

if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nSession ended.")
    except (OSError, ValueError) as error:
        print("Stopped:", error)
