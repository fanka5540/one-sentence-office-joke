"""Contest entry for "The One-Sentence Office Joke-Off".

One original office-life joke in exactly one sentence:
meetings, emails, stray thoughts, and rent on a calendar invite.
Writes the entry line to /output/entry.txt (UTF-8, newline-terminated).
"""

import os

LINE = "Our meeting could have been an email, but the email could have been a thought, and now forty people are paying rent on a calendar invite."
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
