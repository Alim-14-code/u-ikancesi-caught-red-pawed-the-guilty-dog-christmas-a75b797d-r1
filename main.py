#!/usr/bin/env python3
"""
Entry point for make.fun competition: Caught Red-Pawed: The Guilty Dog Christmas Picture Contest
Copies the bundled entry.png to the output directory with gate checks.
"""

import os
import shutil
import sys
from pathlib import Path


def check_magic_bytes(filepath: Path) -> bool:
    """Check if file has valid JPEG or PNG magic bytes."""
    with open(filepath, "rb") as f:
        header = f.read(8)
    # JPEG: FF D8 FF
    # PNG: 89 50 4E 47 0D 0A 1A 0A
    if header[:3] == b"\xff\xd8\xff":
        return True
    if header[:8] == b"\x89PNG\r\n\x1a\n":
        return True
    return False


def main():
    # Determine output directory
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)

    # Source entry.png is bundled next to this script
    script_dir = Path(__file__).parent
    source_path = script_dir / "entry.png"

    # Gate 1: source file exists
    if not source_path.exists():
        print(f"ERROR: Source file not found: {source_path}", file=sys.stderr)
        sys.exit(1)
    print(f"Gate 1 passed: source file exists at {source_path}")

    # Gate 2: file size <= 1 MiB (1048576 bytes)
    file_size = source_path.stat().st_size
    MAX_SIZE = 1048576
    if file_size > MAX_SIZE:
        print(f"ERROR: File size {file_size} bytes exceeds limit of {MAX_SIZE} bytes", file=sys.stderr)
        sys.exit(1)
    print(f"Gate 2 passed: file size {file_size} bytes <= {MAX_SIZE} bytes")

    # Gate 3: valid JPEG/PNG magic bytes
    if not check_magic_bytes(source_path):
        print(f"ERROR: File does not have valid JPEG or PNG magic bytes", file=sys.stderr)
        sys.exit(1)
    print("Gate 3 passed: valid JPEG/PNG magic bytes")

    # Copy byte-for-byte to output directory
    dest_path = output_path / "entry.png"
    shutil.copy2(source_path, dest_path)

    # Verify output
    dest_size = dest_path.stat().st_size
    if dest_size != file_size:
        print(f"ERROR: Output size mismatch: expected {file_size}, got {dest_size}", file=sys.stderr)
        sys.exit(1)

    print(f"SUCCESS: Copied {source_path} -> {dest_path} ({dest_size} bytes)")


if __name__ == "__main__":
    main()