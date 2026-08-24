#!/usr/bin/env python3
"""Generate the icon-data include consumed by misc.c."""

from pathlib import Path
import sys


def main() -> int:
    if len(sys.argv) != 3:
        raise SystemExit(f"usage: {sys.argv[0]} ICON_DIR OUTPUT")

    icon_dir = Path(sys.argv[1])
    output_name = Path(sys.argv[2])
    fallback = (icon_dir / "mini.xterm_48x48.xpm").read_text(encoding="ascii")
    fallback = fallback.replace("static char * ", "static const char * ")
    content = """/* Generated; do not edit. */
#if OPT_BUILTIN_XPMS
#include <data/icons/mini.xterm.xpms>
#include <data/icons/filled-xterm.xpms>
#include <data/icons/xterm.xpms>
#include <data/icons/xterm-color.xpms>
#else
%s
#endif
""" % fallback.rstrip()
    output_name.write_text(content, encoding="ascii")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
