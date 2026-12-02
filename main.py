# SPDX-License-Identifier: MIT
"""Apakah semua air sama? — make.fun entry.

Writes exactly one line to /output/entry.txt: a witty Indonesian
one-liner answering whether all water is the same, and why.

The line (111 characters, 113 bytes UTF-8, within the 1-140 gate):
"Tidak: air mata asin, air kelapa manis, air janji cuma
manis di awal — sama-sama H2O, beda rasa dan beda nasib."
"""

import os

LINE = "Tidak: air mata asin, air kelapa manis, air janji cuma manis di awal \u2014 sama-sama H2O, beda rasa dan beda nasib."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = LINE.strip()
    if not (1 <= len(text) <= 140):
        raise ValueError(f"entry must be 1-140 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    # Round-trip check: what the grader reads must be exactly the line.
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        assert f.read().strip() == text


if __name__ == "__main__":
    main()
