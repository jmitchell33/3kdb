#!/usr/bin/env python3
"""Build common/gags/gags_area.tin and gags_combat_guild.tin from the small gag files.

tt++ reads the small files in common/gags/area and common/gags/guild. Other clients only know
the two big file names, so those are kept as plain lists of the same #gag lines.
Run this after changing a small file. With --check it only says whether the lists are current.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GAGS = ROOT / "common" / "gags"
LISTS = {"area": ("gags_area.tin", "Area"), "guild": ("gags_combat_guild.tin", "Guild")}
READ = re.compile(r"^\s*#read\s+(\S+?);?\s*$", re.I)
KEEP = re.compile(r"^\s*(#gag\s*\{.*\}\s*;|#nop\s*--\s*.+;)\s*$", re.I)

# A long message that wraps: an #action on its own line that gags the line it matched first thing
WRAP = re.compile(r"^\s*#action\s*(\{.*\})\s*\n\s*\{\s*\n\s*#line gag;", re.I | re.M)


def build(folder, title):
    """Return the text of one big list."""
    out = [
        f"#NOP -- {title} gags as one list, made by scripts/gag_lists.py. tt++ does not read it;",
        f"#NOP -- Change the files in common/gags/{folder} and run that script, never this file;",
    ]
    for line in (GAGS / folder / "index.tin").read_text().splitlines():
        found = READ.match(line)
        if not found:
            continue
        out.append("")
        text = (ROOT / found.group(1)).read_text()
        text = WRAP.sub(r"#gag \1;", text)
        out += [row.strip() for row in text.splitlines() if KEEP.match(row)]
    return "\n".join(out) + "\n"


def main():
    """Write the lists, or check them."""
    check = "--check" in sys.argv[1:]
    stale = 0
    for folder, (name, title) in LISTS.items():
        path = GAGS / name
        text = build(folder, title)
        if path.read_text() == text:
            continue
        stale += 1
        if not check:
            path.write_text(text)
        print(f"{name}: {'out of date, run scripts/gag_lists.py' if check else 'updated'}")
    return 1 if check and stale else 0


if __name__ == "__main__":
    sys.exit(main())
