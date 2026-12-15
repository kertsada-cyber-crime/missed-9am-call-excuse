"""Missed the 9 AM Call? Best One-Line Excuse Wins.

Writes one excuse line for a missed 9 AM call to /output/entry.txt.
Stdlib only, deterministic: the same line on every run.
"""
import os

LINE = "My phone was on Do Not Disturb because last night's me thought 9 AM was a suggestion, not a summons."


def main():
    assert 1 <= len(LINE) <= 120, "line must be 1-120 characters"
    assert "\n" not in LINE, "line must be a single line"
    assert LINE == LINE.strip(), "line must not start or end with whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
