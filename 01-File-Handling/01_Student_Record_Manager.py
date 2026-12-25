"""01 Student Records"""
import csv
from pathlib import Path


def ask(label):
    while True:
        value = input(label + ": ").strip()
        if value:
            return value
        print("Please enter a value.")


FILE = Path(__file__).with_suffix(".txt")


def load():
    records = {}
    if FILE.exists():
        with FILE.open(encoding="utf-8", newline="") as source:
            for roll, name, department in csv.reader(source):
                records[roll] = {"Name": name, "Department": department}
    return records


def save(data):
    temp = FILE.with_suffix(".txt.tmp")
    with temp.open("w", encoding="utf-8", newline="") as target:
        writer = csv.writer(target)
        for roll, row in data.items():
            writer.writerow([roll, row["Name"], row["Department"]])
    temp.replace(FILE)
    print("Saved.")


KEY = 'Roll number'
FIELDS = ['Name', 'Department']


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
