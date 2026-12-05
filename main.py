"""Alarm-clock resignation entry: copy entry.txt to the output dir.

Reads the single-line entry shipped beside this program and writes it
byte-for-byte to <output>/entry.txt, then verifies the copy by SHA-256.

Output directory: $MAKEFUN_OUTPUT_DIR when set, otherwise /output
(the sandbox path the competition rules name).
"""

import hashlib
import os
import sys
from pathlib import Path


SOURCE = Path(__file__).resolve().parent / "entry.txt"
OUTPUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
TARGET = OUTPUT_DIR / "entry.txt"


def sha256_hex(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def main() -> int:
    if not SOURCE.is_file():
        print(f"missing entry file: {SOURCE}", file=sys.stderr)
        return 1

    data = SOURCE.read_bytes()

    text = data.decode("utf-8")
    if not (1 <= len(text) <= 199):
        print(f"entry must be 1-199 characters, got {len(text)}",
              file=sys.stderr)
        return 1
    if not text.strip():
        print("entry must not be only whitespace", file=sys.stderr)
        return 1
    if "\n" in text.strip():
        print("entry must be a single line", file=sys.stderr)
        return 1

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    TARGET.write_bytes(data)

    copied = TARGET.read_bytes()
    if sha256_hex(copied) != sha256_hex(data):
        print("output differs from source (SHA-256 mismatch)",
              file=sys.stderr)
        return 1

    print(f"wrote {TARGET} ({len(copied)} bytes, "
          f"sha256 {sha256_hex(copied)})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
