#!/usr/bin/env python3
"""Convert all EMF files in a folder to SVG files with serial numbering.

This script uses Inkscape's CLI for conversion:
https://inkscape.org/
"""

from __future__ import annotations

import argparse
import re
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Iterable


def natural_sort_key(text: str) -> list[object]:
    """Sort strings in human order, e.g. Picture2 before Picture10."""
    return [int(part) if part.isdigit() else part.lower() for part in re.split(r"(\d+)", text)]


def find_inkscape(explicit_path: str | None) -> str:
    """Resolve the Inkscape executable path."""
    if explicit_path:
        return explicit_path

    candidate = shutil.which("inkscape")
    if candidate:
        return candidate

    # Common Windows install path fallback.
    fallback = Path(r"C:\Program Files\Inkscape\bin\inkscape.exe")
    if fallback.exists():
        return str(fallback)

    raise FileNotFoundError(
        "Could not find Inkscape executable. Install Inkscape or pass --inkscape PATH."
    )


def convert_emf_files(
    input_dir: Path,
    output_dir: Path,
    prefix: str,
    start: int,
    digits: int,
    inkscape_path: str,
) -> tuple[int, list[tuple[Path, str]]]:
    """Convert .emf files to serially numbered .svg files.

    Returns:
        (converted_count, failures)
    """
    emf_files = sorted(input_dir.glob("*.emf"), key=lambda p: natural_sort_key(p.name))

    if not emf_files:
        return 0, []

    output_dir.mkdir(parents=True, exist_ok=True)

    failures: list[tuple[Path, str]] = []
    serial = start

    for emf_file in emf_files:
        output_name = f"{prefix}{serial:0{digits}d}.svg"
        output_path = output_dir / output_name

        cmd = [
            inkscape_path,
            str(emf_file),
            "--export-type=svg",
            f"--export-filename={output_path}",
        ]

        try:
            subprocess.run(cmd, check=True, capture_output=True, text=True)
            print(f"Converted: {emf_file.name} -> {output_name}")
            serial += 1
        except subprocess.CalledProcessError as exc:
            error_msg = exc.stderr.strip() or exc.stdout.strip() or str(exc)
            failures.append((emf_file, error_msg))
            print(f"Failed: {emf_file.name}", file=sys.stderr)

    return serial - start, failures


def parse_args(argv: Iterable[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Convert all .emf files in a folder to serially numbered .svg files."
    )
    parser.add_argument(
        "--input-dir",
        default="images",
        help="Folder containing .emf files (default: images)",
    )
    parser.add_argument(
        "--output-dir",
        default="images",
        help="Folder to write .svg files (default: images)",
    )
    parser.add_argument(
        "--prefix",
        default="img",
        help="Output file prefix (default: img)",
    )
    parser.add_argument(
        "--start",
        type=int,
        default=1,
        help="Starting serial number (default: 1)",
    )
    parser.add_argument(
        "--digits",
        type=int,
        default=0,
        help="Zero-padding width for numbering (default: 0)",
    )
    parser.add_argument(
        "--inkscape",
        default=None,
        help="Path to Inkscape executable (default: auto-detect)",
    )
    return parser.parse_args(argv)


def main(argv: Iterable[str]) -> int:
    args = parse_args(argv)

    input_dir = Path(args.input_dir)
    output_dir = Path(args.output_dir)

    if not input_dir.exists() or not input_dir.is_dir():
        print(f"Input folder not found: {input_dir}", file=sys.stderr)
        return 1

    try:
        inkscape_path = find_inkscape(args.inkscape)
    except FileNotFoundError as exc:
        print(str(exc), file=sys.stderr)
        return 2

    converted, failures = convert_emf_files(
        input_dir=input_dir,
        output_dir=output_dir,
        prefix=args.prefix,
        start=args.start,
        digits=args.digits,
        inkscape_path=inkscape_path,
    )

    print(f"\nConverted {converted} file(s).")

    if failures:
        print(f"{len(failures)} file(s) failed:", file=sys.stderr)
        for emf_file, error in failures:
            print(f"- {emf_file.name}: {error}", file=sys.stderr)
        return 3

    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
