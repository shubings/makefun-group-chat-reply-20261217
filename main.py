#!/usr/bin/env python3
"""One Reply That Ends Any Group-Chat Argument entry."""
import os
from pathlib import Path

ENTRY = """Official ruling: you're both right, you're both exhausting, and the first person to reply again is hosting dinner for everyone."""

CAP = 280


def main() -> None:
    assert 1 <= len(ENTRY) <= CAP, len(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        Path(out_dir).mkdir(parents=True, exist_ok=True)
        target = Path(out_dir) / "entry.txt"
        target.write_text(ENTRY, encoding="utf-8")
    except OSError:
        Path("./entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
