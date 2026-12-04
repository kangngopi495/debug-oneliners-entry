"""Laugh Out Loud Debugging One-Liners entry.

Writes one debugging one-liner to /output/entry.txt.
Standard library only.
"""

import os

ENTRY = (
    "After six hours and 47 print statements, I found the bug: "
    "the semicolon I typed at 3am was actually a Greek question mark, "
    "which looks exactly like one and had been mocking me since Tuesday."
)


def main():
    line = ENTRY.strip()
    if not line or len(line) > 240:
        raise ValueError("entry must be 1-240 characters")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(line)


if __name__ == "__main__":
    main()
