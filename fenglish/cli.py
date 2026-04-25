"""Command-line interface for the converter."""

from __future__ import annotations

import argparse
import sys

from .converter import Converter, Direction


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="finglish-oc", description="Convert Farsi and Finglish text.")
    parser.add_argument("text", nargs="*", help="Text to convert. If omitted, read from stdin.")
    parser.add_argument("--direction", choices=[d.value for d in Direction], default=Direction.AUTO.value)
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    text = " ".join(args.text).strip() or sys.stdin.read().strip()
    if not text:
        print("No input text provided.", file=sys.stderr)
        return 2
    print(Converter().convert(text, args.direction))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
