"""18 Banking"""
import json
import re
from pathlib import Path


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
    accounts = load()
    print("Practice accounts only. Use fictional data.")
    while True:
        choice = input("1 Open   2 Deposit   3 Withdraw   4 Balance   0 Exit: ")
        if choice == "0":
            return
        if choice not in ("1", "2", "3", "4"):
            continue
        key = ask("Account ID")
        if choice == "1":
            if key in accounts:
                print("Already exists.")
                continue
            accounts[key] = {"name": ask("Name"), "balance": 0}
        elif key not in accounts:
            print("Unknown account.")
            continue
        elif choice == "2":
            accounts[key]["balance"] += amount()
        elif choice == "3":
            debit = amount()
            if debit > accounts[key]["balance"]:
                print("Insufficient funds.")
                continue
            accounts[key]["balance"] -= debit
        if choice != "4":
            save(accounts)
        print("Balance:", display(accounts[key]["balance"]))

if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nSession ended.")
    except (OSError, ValueError) as error:
        print("Stopped:", error)
