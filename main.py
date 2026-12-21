"""Grandpa remembers, in one line, for a make.fun contest."""

import os
from pathlib import Path

ENTRY = (
    "Back in my day we didn't have Wi-Fi, "
    "we had to walk uphill to be ignored "
    "by people in person."
)


def save_copy(text: str) -> None:
    target = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if target:
        folder = Path(target)
        folder.mkdir(parents=True, exist_ok=True)
        (folder / "entry.txt").write_text(text + "\n", encoding="utf-8")


def main() -> None:
    # Print the entry, then save a copy if the grader named a folder.
    print(ENTRY)
    save_copy(ENTRY)


if __name__ == "__main__":
    main()
