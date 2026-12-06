"""Contest entry for "The One-Sentence Office Joke-Off".

One original office-life joke in exactly one sentence:
a suggestion box, a shredder, and morale processed at record speed.
Writes the entry line to /output/entry.txt (UTF-8, ending with a newline).
"""

import os

LINE = "We replaced the suggestion box with a shredder to cut out the middleman, and morale has never been processed faster."
OUTPUT_PATH = "/output/entry.txt"


def write_entry(path, text):
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


def main():
    write_entry(OUTPUT_PATH, LINE)


if __name__ == "__main__":
    main()
