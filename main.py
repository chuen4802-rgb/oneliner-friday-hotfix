#!/usr/bin/env python3
"""Friday 5 PM Hotfix: the sharpest one-line commit message.

Writes one git commit line for a Friday 5 PM production hotfix to
/output/entry.txt. The line names what broke and that it is fixed,
in as few hard words as possible.

The line: fix(db): the 5 PM migration renamed the users table; renamed back
"""

import os

LINE = "fix(db): the 5 PM migration renamed the users table; renamed back"
OUT = "/output/entry.txt"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(LINE)
    with open(OUT, encoding="utf-8") as f:
        text = f.read()
    assert text == LINE, "round-trip mismatch"
    assert text == text.strip(), "entry has leading or trailing whitespace"
    assert text.strip(), "entry is blank"
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 100, "entry must be 1-100 characters"
    print(f"Wrote {len(text)} characters to {OUT}")


if __name__ == "__main__":
    main()
