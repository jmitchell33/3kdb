"""Post one record from 3kdb to 3kpi.

Usage: python3 scripts/3kpiPost.py <endpoint> <file>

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
    return {k: v.strip() for k, v in fields.items() if v.strip() != ""}


def main():
    if len(sys.argv) != 3:
        log("Usage: 3kpiPost.py <endpoint> <file>")
        return 1
    endpoint, path = sys.argv[1], sys.argv[2]
    try:
        data = read_fields(path)
    except FileNotFoundError:
        log(f"{endpoint}: file not found: {path}")
        return 1
    finally:
        if os.path.exists(path):
            os.remove(path)
    if not data:
        log(f"{endpoint}: nothing to post")
        return 1

    # tintin starts each post in the background, so wait for any earlier post to
    # finish first. A room then has to land before the monsters standing in it
    try:
        import fcntl
        lock = open(os.path.join(os.path.dirname(path) or ".", "3kpiPost.lock"), "w")
        fcntl.flock(lock, fcntl.LOCK_EX)
    except ImportError:
        pass

    name = data.get("short") or data.get("room_short") or data.get("name") or data.get("character") or ""
    headers = threekpi.headers()
    for attempt in (1, 2):
        try:
            res = requests.post(threekpi.url(endpoint), json=data, headers=headers, timeout=20)
            break
        except requests.exceptions.SSLError as e:
            if attempt == 2:
                log(f"{endpoint} '{name}': SSL error: {e}")
                return 1
            time.sleep(3)
        except requests.exceptions.RequestException as e:
            log(f"{endpoint} '{name}': {e}")
            return 1
    log(f"{endpoint} '{name}': {res.status_code} {res.text[:500]}")
    return 0 if res.ok else 1


if __name__ == "__main__":
    sys.exit(main())
