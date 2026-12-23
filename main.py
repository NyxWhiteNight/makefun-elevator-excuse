"""The elevator explains why it stopped between floors."""

import os
from pathlib import Path

ENTRY = ("I stopped between floors because the guy from 7 pressed every "
         "button again, and I wanted him to think about what he did.")


def main():
    if "\n" in ENTRY or not 1 <= len(ENTRY) <= 160:
        raise ValueError("one line, 1 to 160 characters")
    if not ENTRY.startswith("I "):
        raise ValueError("elevator speaks in first person")
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
