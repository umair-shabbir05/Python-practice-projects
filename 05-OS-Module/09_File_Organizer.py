"""09 File Organizer"""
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
    categories = {
        "Images": ".jpg .jpeg .png .gif .webp .bmp",
        "Videos": ".mp4 .mov .mkv .avi .webm",
        "Documents": ".pdf .doc .docx .txt .xlsx .pptx .csv",
        "Audio": ".mp3 .wav .flac .ogg .m4a"
    }
    moves = []
    for name in sorted(os.listdir(folder), key=str.casefold):
        source = folder / name
        if source.is_symlink() or not source.is_file() or name.startswith("."):
            continue
        if source.resolve() == Path(__file__).resolve():
            continue
        category = "Other"
        for group, extensions in categories.items():
            if source.suffix.lower() in extensions.split():
                category = group
                break
        target = folder / category / name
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
