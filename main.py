"""One-line entry for the make.fun bounty "Turn $25 Into More in 7 Days: One Line" — a single line of at most 240 characters."""

import os

MAX_CHARS = 240
ENTRY_LINE = 'Turn $25 of flour, sugar, butter and eggs into 100 cookies; sell them at $1 each outside the Saturday market, bank $100 by Sunday, and double the batch next week.'


def emit_entry():
    assert 1 <= len(ENTRY_LINE) <= MAX_CHARS
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY_LINE)


if __name__ == "__main__":
    emit_entry()
