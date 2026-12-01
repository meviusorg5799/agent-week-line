#!/usr/bin/env python3
"""Copy the single entry line to the output directory.

Reads entry.txt beside this script (script-relative, never cwd-relative),
validates it against the gate (UTF-8 text, 1-160 characters, not only
whitespace), and writes it with a trailing newline to
$MAKEFUN_OUTPUT_DIR/entry.txt, defaulting to /output/entry.txt.
"""

import os
import sys
from pathlib import Path


def main() -> int:
    source = Path(__file__).resolve().parent / "entry.txt"
    if not source.is_file():
        print(f"error: entry source not found: {source}", file=sys.stderr)
        return 1

    text = source.read_text(encoding="utf-8")
    line = text.strip()
    if not line:
        print("error: entry is empty or only whitespace", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print(
            "error: entry must be a single line, but entry.txt holds "
            "more than one line",
            file=sys.stderr,
        )
        return 1
    if not 1 <= len(line) <= 160:
        print(
            f"error: entry is {len(line)} characters; the gate allows "
            "1-160 characters",
            file=sys.stderr,
        )
        return 1

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
