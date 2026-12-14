#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Write one original one-liner about daily life with an AI assistant."""

import os

LINE = (
    "I asked my AI assistant to remember everything. Now March me keeps "
    "winning arguments against December me, with citations."
)


def main() -> None:
    # Guard the competition gate: one non-empty line, at most 140 characters.
    assert LINE.strip(), "entry must not be blank"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    assert 1 <= len(LINE) <= 140, f"entry is {len(LINE)} characters, cap is 140"

    output_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
