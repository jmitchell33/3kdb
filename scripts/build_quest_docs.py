#!/usr/bin/env python3
"""Build the quest walkthroughs for qdata (common/quests/quest_data.tin).

Reads the quest pages of wemudtogether.com/quests and writes:

- common/quests/quest_index.tin: one qInfo_<key> variable per quest (number,
  name, points, level, realm, creator, area, directions, description), the
  quest keys in questlist order, and the area each quest belongs to.
- common/quests/info/<key>.tin: the steps of one quest, printed by qdata.
  Quests made of many small parts (Marbles, Scavenger Hunt) get a folder,
  common/quests/info/<key>/<part>.tin, with one file per part.
- docs/quests.md: every quest, readable and searchable outside the game.

The site numbers its quests its own way. The game's questlist has newer quests
and leaves gaps where quests were taken out, so the numbers shown are the
game's, from common/quests/quest_numbers.txt. When the game adds a quest, save
the output of questlist to a file and give it with --questlist to remake that
list. Only the numbers, points and names are kept, never what is solved.

Run it from the repo folder when the site has changed:
    python3 scripts/build_quest_docs.py
It downloads every page again. To reuse pages saved by an earlier run, give
the folder they are in:
    python3 scripts/build_quest_docs.py --cache ~/quest-pages
To update the game's numbers from a saved questlist:
    python3 scripts/build_quest_docs.py --questlist ~/questlist.txt
"""

import argparse
import html
import re
import sys
import time
import urllib.request
from html.parser import HTMLParser
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
AREA_DATA = REPO / "common" / "areas" / "area_data.tin"
INDEX_FILE = REPO / "common" / "quests" / "quest_index.tin"
INFO_DIR = REPO / "common" / "quests" / "info"
DOC_FILE = REPO / "docs" / "quests.md"
NUMBERS_FILE = REPO / "common" / "quests" / "quest_numbers.txt"
QUESTLIST_RE = re.compile(r"^\s*(\d+)\.\s+\([^)]*\)\s+\[\D*(\d+)\D*\]\s+(.+?)\s{2,}"
                          r"(?:Not solved|Solved)")

SITE = "https://wemudtogether.com"
LIST_URL = SITE + "/quests/"
USER_AGENT = "Mozilla/5.0 (3kdb quest builder)"

WIDTH = 78
CMD_ON, CMD_OFF = "\x01", "\x02"

VOID = {"br", "hr", "img", "input", "meta", "link", "wbr", "source"}
SKIP_TAGS = {"script", "style", "button", "input", "label", "img", "figcaption",
             "i", "svg", "noscript", "head", "nav", "header", "footer", "aside"}
SKIP_CLASSES = {"areaclassp", "sr-only", "map-container", "searchbox", "ascii-word",
                "caption-hide"}
INLINE = {"a", "abbr", "b", "code", "em", "i", "s", "small", "span", "strong", "sub",
          "sup", "u", "font", "q", "kbd", "var", "del", "ins", "mark", "cite", "time"}
STAT_RE = {
    "think": re.compile(r"^Thinking\s*:\s*(.+)$", re.I),
    "explore": re.compile(r"^Exploring\s*:\s*(.+)$", re.I),
    "fight": re.compile(r"^Fighting\s*:\s*(.+)$", re.I),
    "points": re.compile(r"^Quest Point Value\s*:\s*(.+)$", re.I),
    "levels": re.compile(r"^Designed for Levels\s*:\s*(.+)$", re.I),
    "creator": re.compile(r"^Created by\s*:\s*(.+)$", re.I),
    "reboot": re.compile(r"^Once per Reboot\s*:\s*(.+)$", re.I),
    "where": re.compile(r"^Search (?:in the |throughout the )?(.+)$", re.I),
}
FROM_RE = re.compile(r"^(?:From|Directions from|To .* from) ([A-Za-z ]+?):\s*(.*)$", re.I)
BACK_RE = re.compile(r"^Return to ([A-Za-z ]+?):\s*(.*)$", re.I)
SOLVED_RE = re.compile(r"\(last solved and updated:\s*([^)]*)\)", re.I)
MIN_PARTS = 20
ROOMCOUNT_RE = re.compile(r",?\s*(?:This area|WMT) has discovered\s+rooms\.?")
MOB_RE = re.compile(r"^[\d.,]+\s*[kKmMbB]?\s*:\s*\S")


# --------------------------------------------------------------------------
# Download
# --------------------------------------------------------------------------

def fetch(url, cache, name):
    """Return the page text, from the cache folder when it is there."""
    path = cache / name if cache else None
    if path and path.exists() and path.stat().st_size:
        return path.read_text(encoding="utf-8", errors="replace")
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(request, timeout=30) as reply:
        text = reply.read().decode("utf-8", errors="replace")
    time.sleep(0.4)
    if path:
        path.write_text(text, encoding="utf-8")
    return text


# --------------------------------------------------------------------------
# A small DOM, enough to walk the pages
# --------------------------------------------------------------------------

class Node:
    def __init__(self, tag, attrs, parent):
        self.tag = tag
        self.attrs = dict(attrs)
        self.parent = parent
        self.kids = []

    @property
    def classes(self):
        return set((self.attrs.get("class") or "").split())

    def find_all(self, test):
        for kid in self.kids:
            if isinstance(kid, Node):
                if test(kid):
                    yield kid
                yield from kid.find_all(test)

    def text(self):
        parts = []
        for kid in self.kids:
            parts.append(kid if isinstance(kid, str) else kid.text())
        return "".join(parts)


class TreeBuilder(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = Node("root", {}, None)
        self.cur = self.root

    def handle_starttag(self, tag, attrs):
        node = Node(tag, attrs, self.cur)
        self.cur.kids.append(node)
        if tag not in VOID:
            self.cur = node

    def handle_startendtag(self, tag, attrs):
        self.cur.kids.append(Node(tag, attrs, self.cur))

    def handle_endtag(self, tag):
        node = self.cur
        while node is not self.root and node.tag != tag:
            node = node.parent
        if node is not self.root:
            self.cur = node.parent

    def handle_data(self, data):
        self.cur.kids.append(data)


def parse(text):
    builder = TreeBuilder()
    builder.feed(text)
    return builder.root


# --------------------------------------------------------------------------
# Page to lines
# --------------------------------------------------------------------------

def clean(text):
    """One line of plain text: single spaces, no characters tt++ would act on."""
    text = html.unescape(text).replace(" ", " ").replace("\xa0", " ")
    text = text.replace("’", "'").replace("‘", "'")
    text = text.replace("“", '"').replace("”", '"')
    text = text.replace("–", "-").replace("—", "-").replace("…", "...")
    text = text.replace(";", ",").replace("{", "(").replace("}", ")")
    text = re.sub(r"[ \t\r\n]+", " ", text)
    return text


class Renderer:
    """Turns a page body into lines: (kind, indent, number, text).

    kind is head, step, text, mud or mob. Commands keep their <...> and are
    marked with CMD_ON and CMD_OFF so they can be coloured.
    """

    def __init__(self, includes):
        self.includes = includes
        self.lines = []
        self.buf = []
        self.kind = "text"
        self.indent = 0
        self.number = ""
        self.in_code = False

    # -- line buffer --
    def flush(self):
        text = clean("".join(self.buf)).strip()
        text = text.replace(CMD_ON + " ", " " + CMD_ON).replace(" " + CMD_OFF, CMD_OFF + " ")
        text = re.sub(" +", " ", text).strip()
        text = ROOMCOUNT_RE.sub("", text).strip(" ,")
        plain = text.replace(CMD_ON, "").replace(CMD_OFF, "").strip()
        if plain and plain not in {"-", "*"}:
            kind = self.kind
            loose = kind in {"mud", "text"} or (kind == "step" and not self.number)
            if loose and MOB_RE.match(plain) and len(plain) < 70:
                kind = "mob"
            self.lines.append((kind, self.indent, self.number, text))
            self.number = ""
        self.buf = []

    def block(self, node, kind=None, indent=None, number=None):
        self.flush()
        saved = (self.kind, self.indent)
        if kind:
            self.kind = kind
        if indent is not None:
            self.indent = indent
        if number is not None:
            self.number = number
        self.walk_kids(node)
        self.flush()
        self.kind, self.indent = saved

    # -- walking --
    def walk_kids(self, node):
        for kid in node.kids:
            if isinstance(kid, str):
                self.buf.append(kid)
            else:
                self.walk(kid)

    def walk(self, node):
        tag, classes = node.tag, node.classes
        include = node.attrs.get("shared-includes")
        if include is not None:
            if include in self.includes:
                self.block(self.includes[include])
            return
        if tag in SKIP_TAGS or classes & SKIP_CLASSES:
            return
        if node.attrs.get("aria-hidden") == "true":
            return
        if tag == "br":
            self.flush()
            return
        if tag == "code":
            self.buf.append(CMD_ON)
            self.walk_kids(node)
            self.buf.append(CMD_OFF)
            return
        if tag in INLINE:
            self.walk_kids(node)
            return
        if tag in {"h1", "h2", "h3", "h4", "h5", "h6", "summary"}:
            self.block(node, kind="head")
            return
        if tag == "blockquote":
            self.block(node, kind="mud", indent=self.indent + 1)
            return
        if tag in {"ol", "ul"}:
            self.walk_list(node, ordered=(tag == "ol"))
            return
        if tag == "tr":
            self.walk_row(node)
            return
        if tag == "dt":
            self.flush()
            self.walk_kids(node)
            self.buf.append(" ")
            return
        if tag == "dd":
            sub = Renderer(self.includes)
            sub.walk_kids(node)
            sub.flush()
            self.buf.append(", ".join(line[3] for line in sub.lines))
            self.flush()
            return
        self.block(node)

    def walk_list(self, node, ordered):
        self.flush()
        saved = self.indent
        if self.kind == "step":
            self.indent += 1
        count = 0
        for kid in node.kids:
            if isinstance(kid, Node) and kid.tag == "li":
                count += 1
                mark = f"{count}." if ordered else "-"
                self.block(kid, kind="step", indent=self.indent, number=mark)
            elif isinstance(kid, Node):
                self.walk(kid)
        self.indent = saved

    def walk_row(self, node):
        self.flush()
        cells = [kid for kid in node.kids if isinstance(kid, Node) and kid.tag in {"td", "th"}]
        has_block = any(sub.tag in {"h3", "h4", "br", "p", "div", "ol", "details"}
                        for cell in cells for sub in cell.find_all(lambda n: True))
        if has_block:
            for cell in cells:
                self.block(cell)
            return
        texts = []
        for cell in cells:
            sub = Renderer(self.includes)
            sub.walk_kids(cell)
            sub.flush()
            texts.append(" ".join(line[3] for line in sub.lines))
        texts = [text for text in texts if text]
        if texts:
            self.lines.append(("text", self.indent, "", " | ".join(texts)))


def render(node, includes):
    renderer = Renderer(includes)
    renderer.walk_kids(node)
    renderer.flush()
    return renderer.lines


def plain(text):
    return text.replace(CMD_ON, "").replace(CMD_OFF, "").strip()


def bare_cmd(text):
    """Directions text without the <> the site puts round commands."""
    text = plain(text)
    return re.sub(r"<([^<>]*)>", r"\1", text).strip()


# --------------------------------------------------------------------------
# One quest
# --------------------------------------------------------------------------

def split_header(lines, quest):
    """Pull the stats, description and directions out of the top of the page."""
    body = []
    seen_heading = False
    desc = []
    for kind, indent, number, text in lines:
        words = plain(text)
        if not seen_heading:
            if kind == "head" and words.lower() == quest["name"].lower().replace("*", ""):
                continue
            if words.lower().startswith("<questlist"):
                continue
            matched = False
            for field, pattern in STAT_RE.items():
                match = pattern.match(words)
                if match and not quest.get(field):
                    quest[field] = match.group(1).strip().strip("()")
                    matched = True
                    break
            if matched:
                continue
            match = FROM_RE.match(words)
            if match and not quest.get("from"):
                quest["from_realm"] = match.group(1).strip()
                quest["from"] = bare_cmd(match.group(2))
                continue
            match = BACK_RE.match(words)
            if match and not quest.get("back"):
                quest["back"] = bare_cmd(match.group(2))
                continue
            if kind == "head":
                seen_heading = True
            elif kind == "text" and not body and words.lower().startswith("area name:"):
                quest["area_name"] = words.split(":", 1)[1].strip()
                continue
            elif kind == "text" and not body and not words.lower().startswith("area/rating"):
                desc.append(words)
                continue
            elif words.lower().startswith("area/rating"):
                continue
        solved = SOLVED_RE.search(words)
        if solved:
            quest["solved"] = solved.group(1).strip()
            continue
        body.append((kind, indent, number, text))
    quest["desc"] = " ".join(desc)
    return body


def find_parts(main):
    """Sub parts like single marbles: table rows holding a details block named by an h3.

    Other details blocks (hints, extra notes) stay in the quest text.
    """
    parts = []
    for details in main.find_all(lambda n: n.tag == "details" and "details-area" in n.classes):
        summary = next(details.find_all(lambda n: n.tag == "summary"), None)
        heading = summary and next(summary.find_all(lambda n: n.tag == "h3"), None)
        title = clean(heading.text()).strip() if heading else ""
        row = details.parent
        while row is not None and row.tag != "tr":
            row = row.parent
        if not title or row is None:
            continue
        cells = [kid for kid in row.kids if isinstance(kid, Node) and kid.tag == "td"]
        where = clean(cells[-1].text()).strip() if len(cells) > 1 else ""
        key = part_key(details.attrs.get("id") or title.split(" - ")[0])
        parts.append((title, where, details, key))
    return parts


def missing_list(main):
    """Names in the 'click here to see ... missing' boxes, joined with commas."""
    names = []
    for details in main.find_all(lambda n: n.tag == "details" and "detailsbtn" in n.classes):
        for cell in details.find_all(lambda n: n.tag == "td"):
            name = clean(cell.text()).strip()
            if name:
                names.append(name)
        details.kids = []
    return names


def detach(nodes):
    for node in nodes:
        if node.parent is not None and node in node.parent.kids:
            node.parent.kids.remove(node)


def build_quest(quest, page, includes):
    root = parse(page)
    main = next(root.find_all(lambda n: n.tag == "main"), root)
    quest["missing"] = missing_list(main)
    parts = find_parts(main)
    if len(parts) < MIN_PARTS:
        parts = []
    part_data = []
    for title, where, details, key in parts:
        summary = [kid for kid in details.kids if isinstance(kid, Node) and kid.tag == "summary"]
        detach(summary)
        lines = render(details, includes)
        if title.lower().startswith("more ") or all(line[0] == "head" for line in lines):
            continue
        part_data.append({"name": title, "where": where, "lines": lines, "key": key})
    rows = set()
    for _, _, details, _ in parts:
        row = details.parent
        while row is not None and row.tag != "tr":
            row = row.parent
        if row is not None:
            rows.add(id(row))
    for table in list(main.find_all(lambda n: n.tag == "table")):
        table.kids = [kid for kid in table.kids
                      if not (isinstance(kid, Node) and id(kid) in rows)]
        for body in table.find_all(lambda n: n.tag == "tbody"):
            body.kids = [kid for kid in body.kids
                         if not (isinstance(kid, Node) and id(kid) in rows)]
    lines = render(main, includes)
    quest["body"] = tidy(split_header(lines, quest), quest)
    quest["parts"] = part_data
    for part in part_data:
        part["lines"] = tidy(part["lines"], quest)


def tidy(lines, quest):
    """Drop page chrome lines (table headers, search hints) and repeats."""
    out = []
    drop = re.compile(r"^(# Name.*|# \| Name.*|Name \| Location|Map of Area|Close Details|"
                      r"Click on .*|Click here to see .*)$", re.I)
    for line in lines:
        words = plain(line[3])
        if drop.match(words):
            continue
        if out and out[-1] == line:
            continue
        out.append(line)
    while out and out[-1][0] == "head":
        out.pop()
    return out


# --------------------------------------------------------------------------
# Quest list
# --------------------------------------------------------------------------

def read_list(page):
    quests = []
    for row in re.findall(r"<tr>(.*?)</tr>", page, re.S):
        cells = re.findall(r"<td>(.*?)</td>", row, re.S)
        if len(cells) < 5:
            continue
        values = []
        for cell in (cells[0], cells[2], cells[3]):
            found = re.findall(r'class="areaclass">(.*?)<', cell)
            values.append(clean(found[0]).strip() if found else "")
        link = re.findall(r'href="([^"]+)"', cells[1])
        name = clean(re.sub(r"<[^>]+>", "", cells[1])).strip()
        newbie = name.endswith("*")
        name = name.rstrip("*").strip()
        realm = clean(re.sub(r"<[^>]+>", "", cells[4])).strip()
        quests.append({
            "num": values[0], "name": name, "lvl": values[1], "pts": values[2],
            "realm": realm, "newbie": newbie,
            "url": link[0].rstrip("/") if link else "",
            "removed": realm.lower() == "removed",
        })
    return quests


def name_key(name):
    return re.sub(r"[^a-z0-9]", "", name.lower())


def save_numbers(raw_file):
    """Keep the number, points and name of each line of a saved questlist."""
    rows = []
    for line in raw_file.read_text(encoding="utf-8", errors="replace").splitlines():
        match = QUESTLIST_RE.match(line)
        if match:
            rows.append(f"{match.group(1)} {match.group(2)} {match.group(3).strip()}")
    if not rows:
        sys.exit(f"No questlist lines found in {raw_file}")
    header = ("# The game's questlist: number, quest points and name. Read by "
              "scripts/build_quest_docs.py.\n")
    NUMBERS_FILE.write_text(header + "\n".join(rows) + "\n", encoding="utf-8")
    print(f"Wrote {len(rows)} quests to {NUMBERS_FILE.relative_to(REPO)}")


def read_numbers():
    """(number, points, name) for each quest in the game's questlist."""
    rows = []
    for line in NUMBERS_FILE.read_text(encoding="utf-8").splitlines():
        match = re.match(r"^(\d+) (\d+) (.+)$", line)
        if match:
            rows.append((int(match.group(1)), match.group(2), match.group(3).strip()))
    return rows


def game_numbers(quests):
    """Give each quest the game's number, and add the game's quests the site lacks.

    A quest taken out of the game has no number there, so it gets the gap the
    game left after the quest before it.
    """
    rows = read_numbers()
    by_name = {name_key(name): (number, points, name) for number, points, name in rows}
    taken = {number for number, _, _ in rows}
    matched = set()
    last = 0
    for quest in quests:
        found = by_name.get(name_key(quest["name"]))
        if found:
            last = found[0]
            quest["num"] = str(found[0])
            matched.add(found[0])
            continue
        if not quest["removed"]:
            print(f"Not in the game's questlist: site #{quest['site']} {quest['name']}")
        if last + 1 not in taken:
            last += 1
            taken.add(last)
            quest["num"] = str(last)
        else:
            quest["num"] = ""
    for number, points, name in rows:
        if number in matched:
            continue
        print(f"Only in the game: #{number} {name}")
        quests.append({
            "num": str(number), "site": "", "name": name, "lvl": "", "pts": points,
            "realm": "", "newbie": False, "url": "", "removed": False,
        })
    quests.sort(key=lambda quest: int(quest["num"]) if quest["num"] else 9999)
    renumber_text(quests)


def renumber_text(quests):
    """'Quest #71' in the site's text becomes the game's number for that quest."""
    numbers = {quest["site"]: quest["num"] for quest in quests if quest["site"] and quest["num"]}

    def swap(match):
        return match.group(1) + numbers.get(match.group(2), match.group(2))

    pattern = re.compile(r"(Quest\s*#\s*)(\d+)", re.I)
    for quest in quests:
        quest["desc"] = pattern.sub(swap, quest.get("desc", ""))
        lines = [quest.get("body", [])] + [part["lines"] for part in quest.get("parts", [])]
        for group in lines:
            for at, (kind, indent, number, text) in enumerate(group):
                group[at] = (kind, indent, number, pattern.sub(swap, text))


def quest_key(quest):
    if quest["url"]:
        return re.sub(r"[^a-z0-9]", "", quest["url"].rsplit("/", 1)[-1].lower())
    return re.sub(r"[^a-z0-9]", "", quest["name"].lower())


def part_key(name):
    return re.sub(r"[^a-z0-9]", "", name.lower()) or "part"


def level_number(text):
    """The lowest level as a number: 0 for Any, 50 for HM (high mortal)."""
    if (text or "").strip().upper() == "HM":
        return "50"
    match = re.match(r"(\d+)", text or "")
    return match.group(1) if match else "0"


def area_keys_by_quest():
    """Quest number to area key, from 'Quest - #12 ...' in the area rewards."""
    found = {}
    info_re = re.compile(r"^#var \{adInfo_(\w+)\} \{(.*)\};\s*$")
    for line in AREA_DATA.read_text(encoding="utf-8").splitlines():
        match = info_re.match(line)
        if not match:
            continue
        rewards = re.search(r"\{rewards\}\{([^{}]*)\}", match.group(2))
        if not rewards:
            continue
        for number in re.findall(r"Quest\s*-\s*#?\s*(\d+)", rewards.group(1)):
            found.setdefault(number, []).append(match.group(1))
    return found


def loose_name(name):
    """An area name for comparing: lower case, no leading 'the', letters and digits only."""
    name = re.sub(r"^the\s+", "", name.lower().strip())
    return re.sub(r"[^a-z0-9]", "", name)


def marble_hint_areas(quest):
    """Areas whose rewards mention marbles but where no marble walkthrough is.

    The site's realm pages list the marble quest as a reward of each area that
    holds one. adata keeps those rewards, so this needs no extra download.
    """
    known = {loose_name(part["where"].split(", ", 1)[-1]) for part in quest["parts"]}
    info_re = re.compile(r"^#var \{adInfo_(\w+)\} \{(.*)\};\s*$")
    hints = []
    for line in AREA_DATA.read_text(encoding="utf-8").splitlines():
        match = info_re.match(line)
        if not match:
            continue
        fields = dict(re.findall(r"\{(\w+)\}\{([^{}]*)\}", match.group(2)))
        if not re.search(r"marble", fields.get("rewards", ""), re.I):
            continue
        if loose_name(fields.get("name", "")) in known:
            continue
        hints.append(f"{fields['name']} ({fields.get('realm', '')})")
    return sorted(hints, key=str.lower)


def area_name(key):
    for line in AREA_DATA.read_text(encoding="utf-8").splitlines():
        if line.startswith("#var {adInfo_" + key + "} "):
            match = re.search(r"\{name\}\{([^{}]*)\}", line)
            return match.group(1) if match else ""
    return ""


def pick_area(quest, by_number, include_paths):
    """The area key for a quest: its directions page first, then area rewards."""
    known = set()
    for line in AREA_DATA.read_text(encoding="utf-8").splitlines():
        match = re.match(r"^#var \{adInfo_(\w+)\} ", line)
        if match:
            known.add(match.group(1))
    for path in include_paths:
        parts = path.strip("/").split("/")
        if len(parts) == 3 and parts[2] == "directions.html":
            key = re.sub(r"[^a-z0-9]", "", parts[1].lower())
            if key in known:
                return key
    keys = by_number.get(quest["site"], [])
    if len(keys) == 1:
        return keys[0]
    for key in keys:
        if key == quest["key"]:
            return key
    return ""


# --------------------------------------------------------------------------
# Writing tt++
# --------------------------------------------------------------------------

def tt_text(text):
    """Text safe inside #echo {...}: % doubled, $ escaped."""
    return text.replace("\\", "/").replace("%", "%%").replace("$", "\\$")


def wrap(text, width):
    """Wrap marked text to lines no wider than width, ignoring the markers."""
    words = text.split(" ")
    lines, cur, cur_len = [], [], 0
    for word in words:
        size = len(plain(word)) if (CMD_ON in word or CMD_OFF in word) else len(word)
        if cur and cur_len + 1 + size > width:
            lines.append(" ".join(cur))
            cur, cur_len = [word], size
        else:
            cur_len = cur_len + (1 if cur else 0) + size
            cur.append(word)
    if cur:
        lines.append(" ".join(cur))
    return lines or [""]


def colour(lines, base):
    """Turn the markers into colours, carrying a command over a line break."""
    out, inside = [], False
    for line in lines:
        text = ("<fff>" if inside else "") + line
        for char in line:
            if char == CMD_ON:
                inside = True
            elif char == CMD_OFF:
                inside = False
        text = text.replace(CMD_ON, "<fff>").replace(CMD_OFF, base or "<088>")
        out.append(text)
    return out


def echo_lines(lines):
    """tt++ #echo lines for a list of rendered lines."""
    out = []
    for kind, indent, number, text in lines:
        pad = "  " + "    " * indent
        if kind == "head":
            body = wrap(plain(text).upper() if len(plain(text)) < 40 else plain(text),
                        WIDTH - len(pad))
            out.extend(f"#echo {{{pad}<ffa>{tt_text(line)}<088>}};" for line in body)
            continue
        if kind == "step":
            mark = f"{number:>3} " if number else "    "
            body = colour(wrap(text, WIDTH - len(pad) - 4), "<088>")
            first = True
            for line in body:
                lead = f"<cfc>{mark}<088>" if first else "    "
                out.append(f"#echo {{{pad}{lead}{tt_text(line)}<088>}};")
                first = False
            continue
        base = {"mud": "<ddd>", "mob": "<faa>"}.get(kind, "")
        extra = ""
        body = colour(wrap(text, WIDTH - len(pad) - len(extra) - 4), base or "<088>")
        for line in body:
            out.append(f"#echo {{{pad}    {extra}{base}{tt_text(line)}<088>}};")
    return out


def tt_field(text):
    """A field inside qInfo_<key>: no double quotes, since tt++ compares fields in quotes."""
    return tt_text(clean(text or "")).replace("\\$", "$").replace('"', "'")


def info_var(quest):
    fields = [
        ("num", quest["num"]), ("name", quest["name"]), ("pts", quest["pts"]),
        ("lvl", quest["lvl"]), ("lvn", level_number(quest["lvl"])),
        ("realm", quest["realm"]), ("newbie", "1" if quest["newbie"] else "0"),
        ("creator", quest.get("creator", "")), ("reboot", quest.get("reboot", "")),
        ("think", quest.get("think", "")), ("explore", quest.get("explore", "")),
        ("fight", quest.get("fight", "")), ("area", quest.get("area", "")),
        ("areaname", quest.get("area_name", "")), ("from", quest.get("from", "")),
        ("fromrealm", quest.get("from_realm", "")), ("back", quest.get("back", "")),
        ("solved", quest.get("solved", "")), ("desc", quest.get("desc", "")),
        ("steps", "1" if quest.get("body") else "0"),
        ("parts", "1" if quest.get("parts") else "0"),
        ("status", "removed" if quest["removed"] else ("" if quest["url"] else "nopage")),
    ]
    inner = "".join(f"{{{name}}}{{{tt_field(value)}}}" for name, value in fields)
    return f"#var {{qInfo_{quest['key']}}} {{{inner}}};"


def write_quest_file(path, title, lines, extra=None):
    out = [
        f"#NOP -- {title}, shown by qdata. Made by scripts/build_quest_docs.py "
        "from wemudtogether.com, do not edit by hand.;",
    ]
    out.extend(extra or [])
    out.extend(echo_lines(lines))
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(out) + "\n", encoding="utf-8")


def write_tt(quests):
    INFO_DIR.mkdir(parents=True, exist_ok=True)
    wanted = set()
    for quest in quests:
        if not quest["url"]:
            continue
        key = quest["key"]
        if quest["body"]:
            path = INFO_DIR / f"{key}.tin"
            write_quest_file(path, f"Quest #{quest['num']} {quest['name']}", quest["body"])
            wanted.add(path)
        for part in quest["parts"]:
            path = INFO_DIR / key / f"{part['key']}.tin"
            write_quest_file(path, f"{quest['name']}: {part['name']}", part["lines"])
            wanted.add(path)
    for old in INFO_DIR.rglob("*.tin"):
        if old not in wanted:
            old.unlink()
    for folder in sorted(INFO_DIR.glob("*"), reverse=True):
        if folder.is_dir() and not any(folder.iterdir()):
            folder.rmdir()

    out = [
        "#NOP ---------------------------------------------------------------------------;",
        "#NOP -- Quest list for qdata (common/quests/quest_data.tin).;",
        "#NOP -- Made by scripts/build_quest_docs.py from wemudtogether.com/quests, do not "
        "edit by hand.;",
        "#NOP -- qInfo_<key> holds one quest. The steps are in common/quests/info/<key>.tin.;",
        "#NOP -- qKeys lists the keys in questlist order. qArea_<area key> lists the quests "
        "of one adata area.;",
        "#NOP -- qParts_<key> lists the parts of a quest that has many, like single marbles,;",
        "#NOP -- and qPart_<key>_<part> holds the name and place of one part.;",
        "#NOP -- qMissing_<key> lists parts the site knows of but has no walkthrough for.;",
        "#NOP -- qHintAreas_<key> lists areas the site says reward one with no walkthrough yet.;",
        "#NOP ---------------------------------------------------------------------------;",
        "",
        "#var {qKeys} {" + ";".join(quest["key"] for quest in quests) + "};",
        "",
    ]
    out.extend(info_var(quest) for quest in quests)
    out.append("")
    by_area = {}
    for quest in quests:
        if quest.get("area"):
            by_area.setdefault(quest["area"], []).append(quest["key"])
    for area in sorted(by_area):
        out.append(f"#var {{qArea_{area}}} {{{';'.join(by_area[area])}}};")
    out.append("")
    for quest in quests:
        if not quest.get("parts"):
            continue
        keys = [part["key"] for part in quest["parts"]]
        out.append(f"#var {{qParts_{quest['key']}}} {{{';'.join(keys)}}};")
        for part in quest["parts"]:
            out.append(
                f"#var {{qPart_{quest['key']}_{part['key']}}} "
                f"{{{{name}}{{{tt_field(part['name'])}}}{{where}}{{{tt_field(part['where'])}}}}};"
            )
        if quest.get("missing"):
            out.append(f"#var {{qMissing_{quest['key']}}} "
                       f"{{{';'.join(tt_field(name) for name in quest['missing'])}}};")
        if quest.get("hint_areas"):
            out.append(f"#var {{qHintAreas_{quest['key']}}} "
                       f"{{{';'.join(tt_field(name) for name in quest['hint_areas'])}}};")
        out.append("")
    INDEX_FILE.write_text("\n".join(out) + "\n", encoding="utf-8")


# --------------------------------------------------------------------------
# Writing markdown
# --------------------------------------------------------------------------

def md_text(text):
    """Markdown for one line: commands become code, the rest is escaped."""
    out = []
    for piece in re.split(f"({CMD_ON}.*?{CMD_OFF})", text):
        if piece.startswith(CMD_ON):
            inner = plain(piece)
            inner = re.sub(r"^<(.*)>$", r"\1", inner).strip()
            if inner:
                out.append("`" + inner.replace("`", "'") + "`")
        else:
            piece = piece.replace(CMD_ON, "").replace(CMD_OFF, "")
            piece = re.sub(r"([\\*_\[\]|#])", r"\\\1", piece)
            piece = piece.replace("<", "&lt;").replace(">", "&gt;")
            out.append(piece)
    return "".join(out).strip()


def md_lines(lines, level=3):
    """Markdown for rendered lines. Game text keeps its line breaks inside its quote."""
    out = []
    for at, (kind, indent, number, text) in enumerate(lines):
        pad = "    " * indent
        if kind == "head":
            out.extend(["", f"{'#' * level} {plain(text)}", ""])
        elif kind == "step":
            out.append(f"{pad}{number} {md_text(text)}" if number
                       else f"{pad}    {md_text(text)}")
        elif kind in {"mud", "mob"}:
            body = md_text(text)
            if kind == "mob":
                body = f"**{body}**"
            after = lines[at + 1] if at + 1 < len(lines) else None
            if after and after[0] in {"mud", "mob"} and after[1] == indent:
                body += "\\"
            out.append(f"{'    ' * max(indent - 1, 0)}    > {body}")
        elif indent:
            out.append(f"{pad}    {md_text(text)}")
        else:
            out.extend(["", md_text(text), ""])
    return out


def anchor(quest):
    return f"q{quest['num']}-{quest['key']}"


def write_md(quests):
    out = [
        "# Quests",
        "",
        "How to solve each quest in the game's `questlist`, by number. The same text is in the",
        "game with `qdata` (see `qdata help`): `qdata 2` or `qdata bbn` shows a quest,",
        "`qdata` on its own shows the quests of the area you're standing in.",
        "",
        "From the quest pages of [We Mud Together](https://wemudtogether.com/quests/).",
        "This page is made by `scripts/build_quest_docs.py`. Don't edit it by hand.",
        "A `*` after a name means newbies can do it too.",
        "",
        "| # | Quest | Level | Points | Realm |",
        "|---|-------|-------|--------|-------|",
    ]
    for quest in quests:
        name = quest["name"] + (" \\*" if quest["newbie"] else "")
        if quest["url"]:
            name = f"[{name}](#{anchor(quest)})"
        out.append(f"| {quest['num']} | {name} | {quest['lvl']} | {quest['pts']} "
                   f"| {quest['realm']} |")
    for quest in quests:
        if not quest["url"]:
            continue
        out.extend(["", f'<a id="{anchor(quest)}"></a>', "",
                    f"## {quest['num']}. {quest['name']}", ""])
        facts = [
            ("Realm", quest["realm"]), ("Points", quest["pts"]), ("Levels", quest["lvl"]),
            ("Creator", quest.get("creator", "")), ("Once per reboot", quest.get("reboot", "")),
            ("Thinking / exploring / fighting", " / ".join(
                quest.get(field, "?") for field in ("think", "explore", "fight"))),
            ("Area", quest.get("area_name") or area_name(quest.get("area", ""))),
            ("There" + (f" (from {quest['from_realm']})" if quest.get("from_realm") else ""),
             quest.get("from", "")),
            ("Back", quest.get("back", "")), ("Last solved", quest.get("solved", "")),
        ]
        if quest.get("desc"):
            out.extend([md_text(quest["desc"]), ""])
        for label, value in facts:
            if value:
                value = f"`{value}`" if label.startswith(("There", "Back")) else md_text(value)
                out.append(f"- **{label}:** {value}")
        out.append("")
        out.extend(md_lines(quest["body"]))
        if quest.get("missing"):
            out.extend(["", f"**Not found yet:** {md_text(', '.join(quest['missing']))}", ""])
        if quest.get("hint_areas"):
            out.extend(["", "**Areas that reward a marble with no walkthrough yet:** "
                        f"{md_text(', '.join(quest['hint_areas']))}", ""])
        for part in quest["parts"]:
            where = f" ({md_text(part['where'])})" if part["where"] else ""
            out.extend(["", f"### {quest['name']}: {md_text(part['name'])}{where}", ""])
            out.extend(md_lines(part["lines"], level=4))
    text = "\n".join(out)
    text = re.sub(r"\n{3,}", "\n\n", text)
    DOC_FILE.write_text(text.rstrip() + "\n", encoding="utf-8")


# --------------------------------------------------------------------------
# Main
# --------------------------------------------------------------------------

def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--cache", type=Path, help="folder to keep downloaded pages in")
    parser.add_argument("--questlist", type=Path,
                        help="a saved questlist from the game, to update the quest numbers")
    args = parser.parse_args()
    if args.questlist:
        save_numbers(args.questlist.expanduser())
    cache = args.cache.expanduser() if args.cache else None
    if cache:
        (cache / "inc").mkdir(parents=True, exist_ok=True)

    quests = read_list(fetch(LIST_URL, cache, "index.html"))
    by_number = area_keys_by_quest()
    for quest in quests:
        quest["site"] = quest["num"]
    used = set()
    for quest in quests:
        key = quest_key(quest)
        while key in used:
            key += "x"
        used.add(key)
        quest["key"] = key
        quest.setdefault("body", [])
        quest.setdefault("parts", [])
        if not quest["url"]:
            continue
        page = fetch(quest["url"], cache, quest["url"].rsplit("/", 1)[-1] + ".html")
        paths = re.findall(r'shared-includes="([^"]*directions[^"]*)"', page)
        includes = {}
        for path in paths:
            name = path.replace("/", "_")
            fragment = fetch(SITE + path, cache / "inc" if cache else None, name)
            includes[path] = parse(fragment)
        quest["area"] = pick_area(quest, by_number, paths)
        build_quest(quest, page, includes)
        seen = set()
        for part in quest["parts"]:
            while part["key"] in seen:
                part["key"] += "x"
            seen.add(part["key"])
        print(f"Site #{quest['site']} {quest['name']}: {len(quest['body'])} lines, "
              f"{len(quest['parts'])} parts, area {quest['area'] or '-'}")
    for quest in quests:
        if quest.get("key") == "marbles":
            quest["hint_areas"] = marble_hint_areas(quest)
    game_numbers(quests)
    for quest in quests:
        if "key" not in quest:
            key = quest_key(quest)
            while key in used:
                key += "x"
            used.add(key)
            quest.update({"key": key, "body": [], "parts": []})
    write_tt(quests)
    write_md(quests)
    print(f"Wrote {INDEX_FILE.relative_to(REPO)}, {INFO_DIR.relative_to(REPO)}/ "
          f"and {DOC_FILE.relative_to(REPO)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
