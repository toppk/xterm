#!/usr/bin/env python3
"""Generate a class-specific color application-defaults file."""

import argparse
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("input")
    parser.add_argument("output")
    parser.add_argument("--class", dest="resource_class", required=True)
    args = parser.parse_args()

    source = Path(args.input).read_text(encoding="utf-8")
    generated = "".join(
        line.replace("XTerm", args.resource_class, 1)
        for line in source.splitlines(keepends=True)
    )
    Path(args.output).write_text(generated, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
