#!/usr/bin/env python3
"""Generate xterm parser constants or trace tables from a .def file."""

from pathlib import Path
import re
import sys


def main() -> int:
    if len(sys.argv) != 4 or sys.argv[1] not in {"header", "table"}:
        raise SystemExit(f"usage: {sys.argv[0]} header|table INPUT OUTPUT")

    mode, source_name, output_name = sys.argv[1:]
    cases = []
    for line in Path(source_name).read_text(encoding="ascii").splitlines():
        match = re.match(r"^(CASE_[A-Za-z0-9_]+)", line)
        if match:
            cases.append(match.group(1))

    output = ["/* Generated from %s; do not edit. */" % Path(source_name).name]
    for number, name in enumerate(cases):
        if mode == "header":
            output.append(f"#define {name} {number}")
        else:
            output.append(f'{{ {number}, "{name}" }},')
    output.append("")
    Path(output_name).write_text("\n".join(output), encoding="ascii")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
