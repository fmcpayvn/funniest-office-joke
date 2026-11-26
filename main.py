#!/usr/bin/env python3
"""The Funniest Office Joke, Judged Head to Head — make.fun entry.

Writes one office joke, a single line of under two hundred
characters, to /output/entry.txt. The output is fully deterministic:
the same bytes on every run, so the grader's two runs agree exactly.
"""

import os

JOKE = "The reply-all thread about not replying all is now 47 messages deep, and Legal just replied all to tell everyone to stop replying all."

# The gate allows 1–200 characters; keep the joke inside it by construction.
assert len(JOKE) <= 200, "entry must fit the 200-character gate"

OUTPUT_NAME = "entry.txt"


def write_entry(directory):
    """Write the joke to <directory>/entry.txt, creating it if needed."""
    os.makedirs(directory, exist_ok=True)
    with open(os.path.join(directory, OUTPUT_NAME), "w", encoding="utf-8") as f:
        f.write(JOKE)


def main():
    # The harness may point output at $MAKEFUN_OUTPUT_DIR; the rules
    # name /output/entry.txt as the entry's home. Write to the
    # harness directory first, then leave a copy at /output too —
    # but never let the extra copy fail the run.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(out_dir)
    if os.path.abspath(out_dir) != "/output":
        try:
            write_entry("/output")
        except OSError:
            pass


if __name__ == "__main__":
    main()
