"""04 Login"""
from getpass import getpass


def main():
    # Classroom demonstration only. Never put real passwords here.
    for remaining in (2, 1, 0):
        user = input("Username: ").strip()
        password = getpass("Password: ")
        if user == "umair-shabbir" and password == "umair05":
            print("Welcome!")
            return
        print("Incorrect login. Attempts left:", remaining)
    print("Access denied.")

if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nSession ended.")
    except (OSError, ValueError) as error:
        print("Stopped:", error)
