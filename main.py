"""Funniest One-Line Excuse for Being Late.

Writes a single-line excuse (under 200 characters) to entry.txt
in the output directory given by MAKEFUN_OUTPUT_DIR.
"""

import os


EXCUSE = (
    "I was ten minutes early until my GPS decided the fastest route "
    "to work was straight through a parade."
)


def main():
    assert "\n" not in EXCUSE.strip(), "entry must be a single line"
    assert len(EXCUSE) <= 200, "entry must be at most 200 characters"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")
    print(EXCUSE)


if __name__ == "__main__":
    main()
