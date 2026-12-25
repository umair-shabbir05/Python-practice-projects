"""08 Password Generator"""
import secrets
import string


def main():
    while True:
        try:
            length = int(input("Length (12 to 256): "))
            if 12 <= length <= 256:
                break
        except ValueError:
            pass
        print("Choose a whole number from 12 to 256.")

    groups = [string.ascii_lowercase, string.ascii_uppercase, string.digits, "!@#$%&*+-?"]
    # Pick one from each group, fill the rest, then mix the positions.
    chars = [secrets.choice(group) for group in groups]
    alphabet = "".join(groups)
    for _ in range(length - len(groups)):
        chars.append(secrets.choice(alphabet))
    secrets.SystemRandom().shuffle(chars)
    print("".join(chars))

if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nSession ended.")
    except (OSError, ValueError) as error:
        print("Stopped:", error)
