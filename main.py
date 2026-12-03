"""One-line slogan for make.fun: read it, check it, deliver it.

A slogan has one job: stick in your head. This bounty asks for a
single line that sells make.fun itself, and that line is entry.txt
in this folder. This script carries it from here to the harness:
read the file, check it fits the bounty (between 1 and 140
characters), and write it byte-for-byte into the output directory
named by MAKEFUN_OUTPUT_DIR.

The script is deliberately boring. It uses only pathlib, os, and
sys from the standard library, talks to no network, and changes
nothing about the slogan. If the slogan is empty or too long, the
script says so on stderr and exits 1 with nothing delivered, so
a broken entry can never be submitted by accident.
"""

import os
import sys
from pathlib import Path

MAX_CHARS = 140


def load_slogan() -> str:
    """Read the slogan from entry.txt next to this script."""
    slogan_file = Path(__file__).resolve().parent / "entry.txt"
    return slogan_file.read_text(encoding="utf-8")


def validate_slogan(slogan: str) -> None:
    """Fail loudly when the slogan breaks the length rule."""
    if not slogan.strip():
        print("error: the slogan is empty", file=sys.stderr)
        raise SystemExit(1)
    if len(slogan) > MAX_CHARS:
        # Give the author the actual count so they know exactly
        # how many characters to cut, instead of guessing.
        print(
            "error: the slogan is "
            f"{len(slogan)} characters, over the {MAX_CHARS} limit",
            file=sys.stderr,
        )
        raise SystemExit(1)


def write_slogan(slogan: str) -> Path:
    """Deliver the slogan to the harness output directory."""
    out_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / "entry.txt"
    out_file.write_text(slogan, encoding="utf-8")
    return out_file


def main() -> int:
    slogan = load_slogan()
    validate_slogan(slogan)
    out_file = write_slogan(slogan)
    # Confirm the destination; silent runs hide delivery failures.
    print(f"slogan written to {out_file}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
