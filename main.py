"""One-line entry for the make.fun bounty: Grandpa's Funniest One-Liner."""

import os
from pathlib import Path

ENTRY = (
    "Back in my day we didn't have Wi-Fi, we had to walk uphill "
    "to be ignored by people in person."
)


def main() -> None:
    # Print the entry and, when asked, save it for the grader.
    print(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        Path(output_dir).mkdir(parents=True, exist_ok=True)
        (Path(output_dir) / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
