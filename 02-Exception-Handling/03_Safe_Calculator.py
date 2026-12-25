"""03 Safe Calculator"""
from math import isfinite


def main():
    while True:
        op = input("Operation (+ - * /) or q to quit: ").strip()
        if op == "q":
            return
        try:
            if op not in ("+", "-", "*", "/"):
                print("Unknown operation.")
                continue
            a = float(input("First number: "))
            b = float(input("Second number: "))
            if not (isfinite(a) and isfinite(b)):
                raise ValueError
            if op == "+":
                result = a + b
            elif op == "-":
                result = a - b
            elif op == "*":
                result = a * b
            else:
                result = a / b
            print(result if isfinite(result) else "Result too large.")
        except ValueError:
            print("Please enter finite numbers.")
        except ZeroDivisionError:
            print("Cannot divide by zero.")
        finally:
            print("Calculation finished.")

if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nSession ended.")
    except (OSError, ValueError) as error:
        print("Stopped:", error)
