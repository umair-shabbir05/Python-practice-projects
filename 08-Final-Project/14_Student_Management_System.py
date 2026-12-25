"""14 Student Management"""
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


KEY = 'Roll number'
FIELDS = ['Name', 'Semester', 'Department', 'GPA']


def details(old):
    row = old.copy()
    for field in FIELDS:
        while True:
            if field in old:
                value = input(f"{field} [{old[field]}]: ").strip()
                if not value:
                    break
            else:
                value = ask(field)
            try:
                if field == "Semester":
                    value = int(value)
                    if value < 1:
                        raise ValueError
                if field == "GPA":
                    value = float(value)
                    if not 0 <= value <= 4:
                        raise ValueError
            except ValueError:
                print("Use a positive whole semester and GPA from 0 to 4.")
                continue
            row[field] = value
            break
    return row


def show(key, row):
    print(KEY, key)
    for field, value in row.items():
        print(f"  {field}: {value}")


def main():
    records = load()
    while True:
        print("\n1 Add   2 View all   3 Search   4 Update   5 Delete   0 Exit")
        choice = input("Choice: ").strip()
        if choice == "0":
            return
        if choice == "2":
            if not records:
                print("No records yet.")
            for key, row in records.items():
                show(key, row)
            continue
        if choice not in ("1", "3", "4", "5"):
            print("Choose a listed number.")
            continue

        key = ask(KEY)
        if choice == "1":
            if key in records:
                print("Already exists.")
                continue
            records[key] = details({})
            records[key]["Added"] = date.today().isoformat()
            print("Added on", records[key]["Added"])
        elif key not in records:
            print("Record not found.")
            continue
        elif choice == "3":
            show(key, records[key])
            continue
        elif choice == "4":
            print("Press Enter to keep a value.")
            records[key] = details(records[key])
        else:
            show(key, records[key])
            if input("Delete? (y/n): ").lower() != "y":
                continue
            del records[key]
        save(records)

if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nSession ended.")
    except (OSError, ValueError) as error:
        print("Stopped:", error)
