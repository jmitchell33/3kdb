"""Post one record from 3kdb to 3kpi.

Usage: python3 scripts/3kpiPost.py <endpoint> <file> [<endpoint> <file> ...]

Several endpoint/file pairs are posted in the order given, so a monster is saved
before the items it carries, and the items can link to it.

common/3kpi.tin writes the record to <file> with #line log, one line per field
as "field<TAB>value", so no game text goes through a shell or hand-built JSON.
This builds the JSON, posts it with the 3kpi token (see threekpi.py), prints one
line with the reply and deletes the file.

A line that doesn't start with "field<TAB>" carries on the value above it (a
description that spans lines). Empty values are left out so the server uses its
defaults.
"""
import os
import re
import sys
import time

import requests

import threekpi

FIELD = re.compile(r"^([A-Za-z_][A-Za-z0-9_]*)\t(.*)$")


def log(msg):
    print(time.strftime("%Y-%m-%d %H:%M:%S ") + msg, flush=True)


def read_fields(path):
    with open(path, encoding="utf-8", errors="replace") as f:
        lines = f.read().splitlines()
    fields, last = {}, None
    for line in lines:
        m = FIELD.match(line)
        if m:
            last = m.group(1)
            fields[last] = m.group(2)
        elif last is not None:
            fields[last] += "\n" + line
    # examine and lore lines keep their leading spaces (a description can be ASCII art)
    keep_indent = re.compile(r"^(exa|lore)_\d+$")
    return {k: (v.rstrip() if keep_indent.match(k) else v.strip()) for k, v in fields.items() if v.strip() != ""}


def post(endpoint, path, headers):
    """Post one file. Returns True if the server accepted it."""
    try:
        data = read_fields(path)
    except FileNotFoundError:
        log(f"{endpoint}: file not found: {path}")
        return False
    finally:
        if os.path.exists(path):
            os.remove(path)
    if not data:
        log(f"{endpoint}: nothing to post")
        return False

    name = data.get("short") or data.get("room_short") or data.get("name") or data.get("character") or data.get("exa_1") or ""
    for attempt in (1, 2):
        try:
            res = requests.post(threekpi.url(endpoint), json=data, headers=headers, timeout=20)
            break
        except requests.exceptions.SSLError as e:
            if attempt == 2:
                log(f"{endpoint} '{name}': SSL error: {e}")
                return False
            time.sleep(3)
        except requests.exceptions.RequestException as e:
            log(f"{endpoint} '{name}': {e}")
            return False
    log(f"{endpoint} '{name}': {res.status_code} {res.text[:500]}")
    return res.ok


def main():
    args = sys.argv[1:]
    if not args or len(args) % 2:
        log("Usage: 3kpiPost.py <endpoint> <file> [<endpoint> <file> ...]")
        return 1
    pairs = list(zip(args[0::2], args[1::2]))

    # tintin starts each batch in the background, so wait for any earlier batch to
    # finish first. A room then lands before the monsters standing in it
    try:
        import fcntl
        lock = open(os.path.join(os.path.dirname(pairs[0][1]) or ".", "3kpiPost.lock"), "w")
        fcntl.flock(lock, fcntl.LOCK_EX)
    except ImportError:
        pass

    headers = threekpi.headers()
    ok = True
    for endpoint, path in pairs:
        ok = post(endpoint, path, headers) and ok
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
