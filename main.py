#!/usr/bin/env python3
"""Write one original one-line joke (at most 280 characters), to /output/entry.txt.
"""

import os
from pathlib import Path

LINE = (
    'My AI assistant is so polite it apologised to the printer, thanked the error message, and asked the bug if it needed anything else before crashing.'
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
