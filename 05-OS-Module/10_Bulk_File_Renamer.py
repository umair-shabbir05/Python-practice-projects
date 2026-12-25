"""10 Bulk Renamer"""
import os
from pathlib import Path


def main():
    raw = input("Folder path: ").strip().strip('"')
    if not raw:
        return
    folder = Path(raw).expanduser().resolve(strict=True)
    if not folder.is_dir() or folder == folder.parent:
        print("Choose a subfolder.")
        return
    prefix = input("New prefix (e.g. Vacation): ").strip()
    if not prefix or not all(c.isalnum() or c in " _-" for c in prefix):
        print("Use letters, numbers, spaces, underscores or hyphens.")
        return
    number = 0
    moves = []
    for name in sorted(os.listdir(folder), key=str.casefold):
        source = folder / name
        if source.is_symlink() or not source.is_file() or name.startswith("."):
            continue
        if source.resolve() == Path(__file__).resolve():
            continue
        number += 1
        target = folder / f"{prefix}{number}{source.suffix}"
        if source == target:
            continue
        if os.path.lexists(target):
            print("Skipped existing target:", target)
            continue
        moves.append((source, target))
        print(name, "->", target.relative_to(folder))
    if not moves or input("Type YES to apply the preview: ") != "YES":
        print("No changes.")
        return
    for source, target in moves:
        try:
            if target.parent.is_symlink() or os.path.lexists(target):
                print("Skipped:", source)
                continue
            target.parent.mkdir(exist_ok=True)
            os.rename(source, target)
            print("Moved:", source.name)
        except OSError as error:
            print("Could not move", source.name, error)

if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nSession ended.")
    except (OSError, ValueError) as error:
        print("Stopped:", error)
