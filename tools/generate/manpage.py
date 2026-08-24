#!/usr/bin/env python3
"""Fill the build- and install-specific tokens in an xterm man page."""

from pathlib import Path
import argparse
import re


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("input")
    parser.add_argument("output")
    parser.add_argument("--version-header", required=True)
    parser.add_argument("--app-defaults", required=True)
    parser.add_argument("--pixmaps", required=True)
    parser.add_argument(
        "--meta-sends-escape",
        choices=("true", "false"),
        required=True,
    )
    parser.add_argument(
        "--backarrow-key-is-bs",
        choices=("true", "false"),
        required=True,
    )
    parser.add_argument("--strings-max", required=True)
    args = parser.parse_args()

    version_header = Path(args.version_header).read_text(encoding="ascii")
    patch_match = re.search(r"^#define XTERM_PATCH\s+(\d+)$", version_header, re.MULTILINE)
    date_match = re.search(r"^#define XTERM_DATE\s+(\S+)$", version_header, re.MULTILINE)
    if not patch_match or not date_match:
        raise SystemExit(f"cannot read xterm version from {args.version_header}")

    replacements = {
        "__app_date__": date_match.group(1),
        "__app_version__": f"Patch #{patch_match.group(1)}",
        "__default_termname__": "xterm",
        "__default_termid__": "420",
        "__alt_sends_esc__": "false",
        "__meta_sends_esc__": args.meta_sends_escape,
        "__backarrow_is_bs__": args.backarrow_key_is_bs,
        "__backarrow_is_erase__": "false",
        "__delete_is_del__": "maybe",
        "__double_buffer__": "false",
        "__initial_erase__": "false",
        "__default_class__": "XTerm",
        "__apploaddir__": args.app_defaults,
        "__mansuffix__": "1",
        "__miscmansuffix__": "7",
        "__pixmapsdir__": args.pixmaps,
        "__strings_max__": args.strings_max,
        "__utmp_name__": "utmp",
        "__utmp_path__": "/var/run/utmp",
        "__wtmp_name__": "wtmp",
        "__wtmp_path__": "/var/log/wtmp",
    }
    text = Path(args.input).read_text(encoding="utf-8")
    for old, new in replacements.items():
        text = text.replace(old, new)
    Path(args.output).write_text(text, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
