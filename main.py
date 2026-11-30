#!/usr/bin/env python3
"""The Funniest Deadline Excuse — writes one line (<=120 chars) to /output/entry.txt.

The excuse: the dog didn't eat the homework — it sat on the laptop and
emailed the boss a blank page. Concrete detail (dog, laptop, boss, blank
page titled final_FINAL_v2.docx), a surprise twist on the oldest excuse in
the book, and it sounds like something a real person would actually say
out loud. Deterministic, stdlib only, no network, no randomness, no file
reads outside the repository.
"""

import os
from pathlib import Path

LINE = "My dog sat on my laptop and emailed my boss a blank page titled final_FINAL_v2.docx"

MAX_CHARS = 120


def main() -> None:
    text = LINE.strip()
    assert text == LINE, "entry must not need trimming"
    assert 1 <= len(text) <= MAX_CHARS, f"line is {len(text)} chars (max {MAX_CHARS})"
    assert "\n" not in text, "entry must be a single line"
    assert text.strip(), "entry must not be only whitespace"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    # Write exactly the line: no trailing newline, so the gate counts
    # precisely the 83 characters of the excuse.
    target.write_bytes(text.encode("utf-8"))
    print(f"wrote {len(text)} characters ({len(text.encode('utf-8'))} bytes) to {target}")


if __name__ == "__main__":
    main()
