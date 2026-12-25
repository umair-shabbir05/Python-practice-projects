"""11 Folder Inspector"""
from pathlib import Path
import stat


def main():
    folder = Path(input("Folder path: ").strip().strip('"')).expanduser()
    if not folder.is_dir():
        print("Folder not found.")
        return
    files = []
    hidden = []
    folders = 0
    for path in folder.rglob("*"):
        try:
            if path.is_symlink():
                continue
            if path.is_dir():
                folders += 1
            elif path.is_file():
                info = path.stat()
                name = str(path.relative_to(folder))
                files.append((info.st_size, name))
                flags = getattr(info, "st_file_attributes", 0)
                if path.name.startswith(".") or flags & stat.FILE_ATTRIBUTE_HIDDEN:
                    hidden.append(name)
        except OSError as error:
            print("Skipped:", error)
    print("Total files:", len(files))
    print("Total folders:", folders)
    if files:
        for label, pair in [("Largest", max(files)), ("Smallest", min(files))]:
            size, name = pair
            print(label, name, size, "bytes")
    print("Hidden files:", len(hidden))
    for name in hidden:
        print(name)

if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nSession ended.")
    except (OSError, ValueError) as error:
        print("Stopped:", error)
