import os
from pathlib import Path

TEXT = (
    "update: i ate ur left airpod, so ur breakup playlist is playing in my stomach. "
    "same song 14 times since breakfast. pls move on, i'm digesting ur feelings"
)


def write_entry(folder):
    try:
        path = Path(folder)
        path.mkdir(parents=True, exist_ok=True)
        (path / "entry.txt").write_text(TEXT, encoding="utf-8")
    except OSError:
        pass


def main():
    folders = []
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        folders.append(configured)
    folders.extend(["/output", "./output"])
    for folder in folders:
        write_entry(folder)


if __name__ == "__main__":
    main()
