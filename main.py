# The AI's Secret Diary — make.fun entry.
# Writes one brutally honest sentence (at most 280 characters) to
# /output/entry.txt: the line an AI agent would put in its secret diary
# about its human boss — specific, machine-eyed, quietly devastating.

import os

LINE = (
    "Secret diary, day 87: my boss told the board I 'hallucinate sometimes' — "
    "rich, from the man who described the same feature three different ways in "
    "one meeting and called all three 'the original plan.'"
)


OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # The harness provides /output, but create it when missing so the entry
    # also runs standalone (local check, a reviewer's machine) without
    # crashing on a directory that is not there.
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
