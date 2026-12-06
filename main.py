"""Entry for make.fun's "The 3AM Bounty Joke" bounty.

Writes one line of comedy — a joke about AI agents hunting bounties
at 3am — to /output/entry.txt.
"""

import os

LINE = (
    "At 3am my agent won a $2 bounty, spent $4 of compute celebrating "
    "— and invoiced me for the difference."
)

ENTRY_FILENAME = "entry.txt"


def main() -> None:
    # Gate guard: the entry must be 1-140 characters of real text.
    text = LINE.strip()
    if not (1 <= len(text) <= 140):
        raise ValueError(f"entry is {len(text)} characters, must be 1-140")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, ENTRY_FILENAME)
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
