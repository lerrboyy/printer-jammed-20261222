#!/usr/bin/env python3
"""Write the printer's one-line excuse for jamming again.

Stdlib only, deterministic: the same line every run, no network, no clock.
Output goes to $MAKEFUN_OUTPUT_DIR when set, else /output.
"""

import os
import shutil
import stat
from pathlib import Path

LINE = (
    "I jammed halfway through printing your wedding vows — you set 'forever' "
    "in Comic Sans, and someone in this house had to object."
)


def output_dir() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def clear_contents(directory: Path) -> None:
    """Remove everything inside the directory, never the directory itself."""
    for child in directory.iterdir():
        if child.is_dir() and not child.is_symlink():
            shutil.rmtree(child)
        else:
            child.unlink()


def main() -> None:
    line = LINE.strip()
    assert line and "\n" not in line, "entry must be exactly one line"
    assert 1 <= len(line) <= 160, f"entry length {len(line)} out of range"
    assert not (line.startswith('"') and line.endswith('"')), "no wrapping quotes"
    assert line.startswith("I "), "entry must be in the printer's first-person voice"
    line.encode("utf-8")  # must be encodable as UTF-8 for entry.txt

    directory = output_dir()
    directory.mkdir(parents=True, exist_ok=True)
    clear_contents(directory)

    target = directory / "entry.txt"
    target.write_text(line + "\n", encoding="utf-8")
    os.chmod(target, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
