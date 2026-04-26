# SPDX-License-Identifier: EUPL-1.2 OR MIT
# SPDX-AI-Notice: Created with assistance from GPT-5.4
"""Command-line interface for the converter."""

from __future__ import annotations

import argparse
import os
import sys

from .converter import Converter, Direction


def _supports_color(stream: object) -> bool:
    return bool(getattr(stream, "isatty", lambda: False)()) and os.environ.get("TERM") != "dumb"


def _format_warning(message: str) -> str:
    if _supports_color(sys.stderr):
        return f"\033[33m{message}\033[0m"
    return message


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="finglish-oc", description="Convert Farsi and Finglish text.")
    parser.add_argument("text", nargs="*", help="Text to convert. If omitted, read from stdin.")
    parser.add_argument("--direction", choices=[d.value for d in Direction], default=Direction.AUTO.value)
    parser.add_argument("--gpu", action="store_true", help="Use GPU for the G2P backend when available.")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    text = " ".join(args.text).strip() or sys.stdin.read().strip()
    if not text:
        print("No input text provided.", file=sys.stderr)
        return 2
    converter = Converter(use_gpu=args.gpu)
    print(converter.convert(text, args.direction))
    if converter.last_warning:
        print(_format_warning(converter.last_warning), file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
