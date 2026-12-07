"""Contest entry for "The One-Sentence Office Joke-Off" (v3).

One original office-life joke in exactly one sentence, under 200
characters: the fire drill, the only meeting this office is good at.
Writes the entry line to /output/entry.txt (UTF-8, ending with a newline).
"""

import os

OUTPUT_PATH = "/output/entry.txt"
CHAR_LIMIT = 199


def build_line():
    line = "The fire drill is the only meeting where this office moves fast, agrees on an exit strategy, and finishes ahead of schedule."
    # One sentence, one laugh: the drill is the meeting that actually works.
    assert len(line) <= CHAR_LIMIT, "office joke exceeds the character limit"
    assert line.count(".") == 1 and line.endswith("."), "exactly one sentence"
    return line


def main():
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(build_line() + "\n")


if __name__ == "__main__":
    main()
