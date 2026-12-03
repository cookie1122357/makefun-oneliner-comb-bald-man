"""Sell a Comb to a Bald Man in One Line — a pitch for the person who needs it least."""

import os

PITCH = "This comb? Only $5 — and for a man with nothing to lose, it's the one purchase that can never disappoint you."
CAP = 199


def write_entry():
    line = PITCH.strip()
    if len(line) == 0 or len(line) > CAP or "\n" in line:
        raise ValueError("pitch must be one line of 1-%d characters, got %d" % (CAP, len(line)))
    dest = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(dest, exist_ok=True)
    path = os.path.join(dest, "entry.txt")
    with open(path, "w", encoding="utf-8") as out:
        out.write(line)


if __name__ == "__main__":
    write_entry()
