"""13 Expense Tracker"""
import json
import re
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


def amount():
    # Store whole paisa to avoid rounding errors when adding amounts.
    while True:
        text = ask("PKR")
        if re.fullmatch(r"[0-9]{1,10}([.][0-9]{1,2})?", text):
            whole, _, fraction = text.partition(".")
            paisa = int(whole) * 100 + int(fraction.ljust(2, "0"))
            if paisa > 0:
                return paisa
        print("Enter a positive amount such as 500 or 25.50.")


def display(paisa):
    return f"PKR {paisa // 100}.{paisa % 100:02d}"


def main():
    expenses = load()
    while True:
        choice = input("1 Add expense   2 Show expenses and total   0 Exit: ")
        if choice == "0":
            return
        if choice == "1":
            category = ask("Category")
            key = str(len(expenses) + 1)
            expenses[key] = {"date": str(date.today()), "category": category, "paisa": amount()}
            save(expenses)
        elif choice == "2":
            total = 0
            for row in expenses.values():
                print(row["date"], row["category"], display(row["paisa"]))
                total += row["paisa"]
            print("Total:", display(total))

if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nSession ended.")
    except (OSError, ValueError) as error:
        print("Stopped:", error)
