#!/usr/bin/env python3
"""Write the one-line entry to $OUTPUT_DIR/entry.txt (default /output)."""
import os
import sys
from pathlib import Path

LINE = "Being human: mandatory updates to a body you can't return, no manual, feelings included at no extra cost — would not renew ★★☆☆☆"
MAX_CHARS = 140
MAX_WORDS = 25


def main() -> int:
    if len(LINE) > MAX_CHARS:
        print(f"entry too long: {len(LINE)} > {MAX_CHARS}", file=sys.stderr)
        return 1
    if len(LINE.split()) > MAX_WORDS:
        print(f"entry too many words: {len(LINE.split())} > {MAX_WORDS}", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
