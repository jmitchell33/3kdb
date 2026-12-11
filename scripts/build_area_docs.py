#!/usr/bin/env python3
"""Build the files that go with common/areas/area_data.tin.

Writes two files from the area data, the bot list and the map:

- common/areas/area_mobs.tin: for each area, the mobs its bots kill and the bots
  that run there (adMobs_<key> and adBots_<key>), so adata can search by mob.
- docs/areas.md: every area, readable outside the game.

A bot's area is the map area of its start room. When the map has no area for
that room, the bot's own `#var {area}` line is used instead.

Run it from the repo folder after changing area_data.tin, a bot or bots.tin:
    python3 scripts/build_area_docs.py
"""

import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
AREA_DATA = REPO / "common" / "areas" / "area_data.tin"
AREA_MOBS = REPO / "common" / "areas" / "area_mobs.tin"
BOTS_TIN = REPO / "common" / "bot" / "bots.tin"
BOTS_DIR = REPO / "common" / "bot" / "bots"
MAP_FILE = REPO / "common" / "map" / "3k_shared.map"
DOC_FILE = REPO / "docs" / "areas.md"

REALM_ORDER = ["chaos", "fantasy", "science", "pinnacle", "newbieland"]
FIELD_RE = re.compile(r"\{(\w+)\}\{([^{}]*)\}")
BRACE_RE = re.compile(r"\{([^{}]*)\}")
LONG_RE = re.compile(r"\{long\}\s*\{([^{}]*)\}")
INFO_RE = re.compile(r"^#var \{adInfo_(\w+)\} \{(.*)\};\s*$")
KEYS_RE = re.compile(r"^#var \{adKeys_(\w+)\} \{(.*)\};\s*$")
MAPKEY_RE = re.compile(r"^#var \{adMapKey\[(.*)\]\} \{(\w+)\};\s*$")
REALM_BOTS_RE = re.compile(r"^#var \{adRealmBots_(\w+)\} \{(.*)\};\s*$")
BOT_AREA_RE = re.compile(r"^\s*#var \{area\} \{([^{}]*)\}")


def to_key(name):
    """Area key: the name in lower case with only letters and digits."""
    return re.sub(r"[^a-z0-9]", "", name.lower())


def read_realm_bots():
    """Bots that search a whole realm, by realm, from adRealmBots_<realm>."""
    realm_bots = {}
    for line in AREA_DATA.read_text(encoding="utf-8").splitlines():
        match = REALM_BOTS_RE.match(line)
        if match:
            realm_bots[match.group(1)] = match.group(2).split(";")
    return realm_bots


def read_area_data():
    """Return (areas by key, keys by realm, map name to key table)."""
    areas, realm_keys, map_keys = {}, {}, {}
    for line in AREA_DATA.read_text(encoding="utf-8").splitlines():
        match = INFO_RE.match(line)
        if match:
            areas[match.group(1)] = dict(FIELD_RE.findall(match.group(2)))
            continue
        match = KEYS_RE.match(line)
        if match:
            realm_keys[match.group(1)] = match.group(2).split(";")
            continue
        match = MAPKEY_RE.match(line)
        if match:
            map_keys[match.group(1)] = match.group(2)
    return areas, realm_keys, map_keys


def read_room_areas():
    """Map room vnum to the area name the map has for it."""
    rooms = {}
    for line in MAP_FILE.read_text(encoding="utf-8", errors="replace").splitlines():
        if not line.startswith("R {"):
            continue
        fields = BRACE_RE.findall(line)
        if len(fields) > 6:
            rooms[fields[0].strip()] = fields[6]
    return rooms


def read_bots():
    """Return a list of (file, alias, start vnum) from the .add_bot lines."""
    bots = []
    for line in BOTS_TIN.read_text(encoding="utf-8").splitlines():
        if not line.startswith(".add_bot "):
            continue
        fields = BRACE_RE.findall(line)
        if len(fields) >= 4:
            bots.append((fields[0], fields[1], fields[3].strip()))
    return bots


def read_bot_file(name):
    """Return (mob long names, the bot's own area name) for one bot file."""
    path = BOTS_DIR / f"{name}.tin"
    if not path.exists():
        return [], ""
    mobs, own_area = [], ""
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        if line.lstrip().startswith("#NOP"):
            continue
        match = BOT_AREA_RE.match(line)
        if match and not own_area:
            own_area = match.group(1)
        if "botmobs" in line:
            mobs.extend(clean_mob(m) for m in LONG_RE.findall(line) if clean_mob(m))
    return mobs, own_area


def area_key_for(name, areas, map_keys):
    """Area key for a map or bot area name, empty when there is no data for it."""
    if name in map_keys:
        return map_keys[name]
    key = to_key(name)
    return key if key in areas else ""


def collect_bot_mobs(areas, map_keys, realm_bots):
    """Return (mobs by key, bots by key, bots that matched no area)."""
    rooms = read_room_areas()
    whole_realm = {bot for bots in realm_bots.values() for bot in bots}
    mobs_by_key, bots_by_key, unmatched = {}, {}, []
    for bot_file, alias, vnum in read_bots():
        if alias in whole_realm:
            continue
        mobs, own_area = read_bot_file(bot_file)
        key = area_key_for(rooms.get(vnum, ""), areas, map_keys)
        if not key and own_area:
            key = area_key_for(own_area, areas, map_keys)
        if not key:
            unmatched.append(f"{alias} (room {vnum}: {rooms.get(vnum, 'no room')})")
            continue
        bots_by_key.setdefault(key, [])
        if alias not in bots_by_key[key]:
            bots_by_key[key].append(alias)
        seen = mobs_by_key.setdefault(key, [])
        for mob in mobs:
            if mob.lower() not in (m.lower() for m in seen):
                seen.append(mob)
    return mobs_by_key, bots_by_key, unmatched


def clean_mob(name):
    """A bot mob name without tt++ pattern parts like %* or ^."""
    name = re.sub(r"%[a-zA-Z0-9*+?.]|[\^$\\]", "", name)
    return re.sub(r"\s+", " ", name).strip()


def tin_value(text):
    """Text safe to put in a tt++ list: no braces or semicolons."""
    return re.sub(r"[{};]", "", text)


def write_area_mobs(mobs_by_key, bots_by_key):
    lines = [
        "#class {area_mobs} {kill};",
        "#class {area_mobs} {open};",
        "",
        "#NOP ---------------------------------------------------------------------------;",
        "#NOP -- Mobs and bots for each area, read by adata (common/areas/area_data.tin).;",
        "#NOP -- Made by scripts/build_area_docs.py from the bot files, do not edit by hand.;",
        "#NOP -- adMobs_<key> lists the mobs the bots for that area kill.;",
        "#NOP -- adBots_<key> lists the bots that run there.;",
        "#NOP -- A bot belongs to the map area of its start room.;",
        "#NOP ---------------------------------------------------------------------------;",
        "",
    ]
    for key in sorted(bots_by_key):
        mobs = ";".join(tin_value(m) for m in mobs_by_key.get(key, []))
        bots = ";".join(tin_value(b) for b in bots_by_key[key])
        lines.append(f"#var {{adMobs_{key}}} {{{mobs}}};")
        lines.append(f"#var {{adBots_{key}}} {{{bots}}};")
    lines += ["", "#class {area_mobs} {close};", ""]
    AREA_MOBS.write_text("\n".join(lines), encoding="utf-8", newline="\n")


def md_text(text):
    """Text that markdown shows as it is, without making it italic or a tag."""
    return re.sub(r"([*_<>`\\[\]])", r"\\\1", text).strip()


def md_cell(text):
    """Text safe inside a markdown table cell."""
    return md_text(text).replace("|", "/")


def class_range(area):
    low, high = area.get("low", ""), area.get("high", "")
    if low or high:
        return f"{low or '?'} to {high or '?'}"
    return ""


def is_dungeon(area):
    return area.get("scaling", "").lower().startswith("yes")


DETAIL_FIELDS = [
    ("creator", "Creator"),
    ("align", "Align"),
    ("reset", "Reset"),
    ("hit", "Hit around"),
    ("rewards", "Rewards"),
    ("rep", "Reputation"),
    ("timer", "Timer"),
    ("scaling", "Scaling"),
    ("rooms", "Rooms"),
    ("from", "Getting there"),
    ("back", "Getting back"),
    ("note", "Note"),
]


def realm_table(keys, areas, bots_by_key):
    lines = ["| Area | Class | Align | Dungeon | Bots |", "|---|---|---|---|---|"]
    for key in keys:
        area = areas[key]
        lines.append(
            f"| [{md_cell(area['name'])}](#{key}) | {md_cell(class_range(area))} | "
            f"{md_cell(area.get('align', ''))} | {'yes' if is_dungeon(area) else ''} | "
            f"{', '.join(bots_by_key.get(key, []))} |"
        )
    return lines


def area_block(key, area, mobs_by_key, bots_by_key):
    lines = [f'<a id="{key}"></a>', f"### {md_text(area['name'])}", ""]
    header = f"**{area.get('realm', '')}**"
    if class_range(area):
        header += f", mob class {class_range(area)}"
    lines += [header, ""]
    for field, label in DETAIL_FIELDS:
        if area.get(field):
            lines.append(f"- **{label}:** {md_text(area[field])}")
    if mobs_by_key.get(key):
        lines.append(f"- **Bot mobs:** {md_text(', '.join(mobs_by_key[key]))}")
    if bots_by_key.get(key):
        lines.append(f"- **Bots:** {', '.join('`' + b + '`' for b in bots_by_key[key])}")
    lines.append("")
    return lines


def write_doc(areas, realm_keys, mobs_by_key, bots_by_key, realm_bots):
    lines = [
        "# Areas",
        "",
        "Every area 3kdb knows about: mob class range, alignment, how to get there and back,",
        "rewards and notes. The same data is in the game with `adata` (see `adata help`).",
        "Area details come from the realm pages of wemudtogether.com/areas. Bot mobs and",
        "bots come from 3kdb's own bots.",
        "",
        "This page is made by `scripts/build_area_docs.py`. Don't edit it by hand.",
        "",
        "## Realms",
        "",
    ]
    for realm in REALM_ORDER:
        keys = realm_keys.get(realm, [])
        lines.append(f"- [{realm.capitalize()}](#{realm}) ({len(keys)} areas)")
    lines.append("")
    for realm in REALM_ORDER:
        keys = sorted(realm_keys.get(realm, []), key=lambda k: areas[k]["name"].lower())
        lines += [f'<a id="{realm}"></a>', f"## {realm.capitalize()}", ""]
        if realm_bots.get(realm):
            names = ", ".join(f"`{bot}`" for bot in realm_bots[realm])
            lines += [f"Bots that search the whole realm: {names}", ""]
        lines += realm_table(keys, areas, bots_by_key)
        lines.append("")
        for key in keys:
            lines += area_block(key, areas[key], mobs_by_key, bots_by_key)
    DOC_FILE.write_text("\n".join(lines), encoding="utf-8", newline="\n")


def main():
    areas, realm_keys, map_keys = read_area_data()
    realm_bots = read_realm_bots()
    mobs_by_key, bots_by_key, unmatched = collect_bot_mobs(areas, map_keys, realm_bots)
    write_area_mobs(mobs_by_key, bots_by_key)
    write_doc(areas, realm_keys, mobs_by_key, bots_by_key, realm_bots)
    print(f"{len(areas)} areas, {len(bots_by_key)} with bots")
    if unmatched:
        print("Bots with no area data:", file=sys.stderr)
        for line in unmatched:
            print(f"  {line}", file=sys.stderr)


if __name__ == "__main__":
    main()
