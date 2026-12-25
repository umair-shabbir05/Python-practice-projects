"""06 Daily Journal"""
import json
from pathlib import Path
from datetime import date


def ask(label):
    while True:
        value = input(label + ": ").strip()
        if value:
            return value
        print("Please enter a value.")


FILE = Path(__file__).with_suffix(".json")


def load():
    if not FILE.exists():
        return {}
    data = json.loads(FILE.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or not all(isinstance(row, dict) for row in data.values()):
        raise ValueError("Unexpected file format. Check the JSON before continuing.")
    return data


def save(data):
    # Finish writing the new copy before replacing the old one.
    temp = FILE.with_suffix(".json.tmp")
    temp.write_text(json.dumps(data, indent=4, ensure_ascii=False), encoding="utf-8")
    temp.replace(FILE)
    print("Saved.")


def main():
    entries = load()
    while True:
        choice = input("1 Write today   2 View journal   0 Exit: ")
        if choice == "0":
            return
        if choice == "1":
            day = date.today().isoformat()
            if day in entries:
                print("Already written today.")
                continue
            entries[day] = {"text": ask("Reflection")}
            save(entries)
        elif choice == "2":
            for day in sorted(entries):
                print(day, entries[day]["text"])
            if not entries:
                print("No entries yet.")

if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nSession ended.")
    except (OSError, ValueError) as error:
        print("Stopped:", error)
