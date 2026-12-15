"""The 5 A.M. Alarm Clock Text-Off entry.

Writes one short text an alarm clock might send its owner at 5 a.m.
Stdlib only, deterministic, no network, no input files.
"""

import os

# Why this line: no snooze pun, no tired complaint. The clock has a
# social life and a wager riding on you, so its cheer is faintly smug
# and the stakes (losing face to the fridge) land on the first read.
LINE = (
    "It's 5 a.m. I bet the fridge you'd be downstairs in five, "
    "so please don't make me lose to a fridge."
)


def candidate_dirs():
    """Yield output folders in priority order, without duplicates."""
    seen = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    for folder in (env_dir, "/output", os.path.dirname(os.path.abspath(__file__))):
        if folder and folder not in seen:
            seen.append(folder)
            yield folder


def checked_line():
    """Return the line only if it fits the gate: 1-140 chars, ends in '.'."""
    line = LINE.strip()
    if not 1 <= len(line) <= 140 or not line.endswith("."):
        raise ValueError("line does not fit the gate")
    if "\n" in line or "\r" in line:
        raise ValueError("line must stay a single text message")
    return line


def write_line(folder):
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(checked_line() + "\n")
    return path


def main():
    for folder in candidate_dirs():
        try:
            write_line(folder)
            return 0
        except OSError:
            continue
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
