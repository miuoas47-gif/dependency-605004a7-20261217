#!/usr/bin/env python3
"""Write a one-line excuse for needing just one more dependency."""

import os

LINE = (
    "Just one more, I swear — it's a tiny string-padding helper, "
    "and its 847 transitive dependencies are only here for emotional support."
)


def main():
    # Gate check: one non-empty line, 1-200 characters including newline.
    assert "\n" not in LINE and LINE.strip()
    assert 1 <= len(LINE) + 1 <= 200
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
