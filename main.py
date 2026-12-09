#!/usr/bin/env python3
"""The One-Sentence Debugging Rule.

Writes one genuinely useful debugging rule to $OUTPUT_DIR/entry.txt
(default "output"), one line, one trailing newline, deterministic.
Stdlib only, no network, no reads outside this repo.
"""
import os

RULE = (
    "Before you change any code, reproduce the bug once, form a single "
    "falsifiable hypothesis about its cause, and test only that "
    "hypothesis before touching anything else."
)


def main() -> int:
    assert "\n" not in RULE, "rule must be a single line"
    out_dir = os.environ.get("OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RULE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
