"""Send 3kdb's waiting posts to 3kpi.

common/3kpi.tin doesn't post anything itself: each room, monster and item it captures
is written to logs/<user>/3kpi/outbox/ as a file named <time>-<number>-<endpoint>.txt,
one "field<TAB>value" line per field. This sends them, oldest first, so a monster
lands before the items it carries.

Run it from cron in the 3kdb folder, every minute:
    * * * * * cd /mud && python3 scripts/3kpiOutbox.py

- Accepted (2xx): the file is deleted.
- Refused for what's in it (400, 404 and so on): moved to outbox/../failed/ to look at.
- 3kpi down, slow or busy (no answer, 5xx, 401, 403, 429): left where it is, and this
  run stops, so the order holds and the next run tries again.

A file written in the last few seconds is left for the next run, since tintin may still
be writing it. 3kpi does the merging: a room is updated by its vnum, a monster or item
already stored is updated or counted as seen again rather than added twice.
"""
import glob
import importlib.util
import os
import sys
import time

import requests

import threekpi

HERE = os.path.dirname(os.path.abspath(__file__))
LOG = os.path.join(threekpi.ROOT, "logs", "3kpiOutbox.log")
YOUNG = 3       # seconds: newer files may still be being written
RUN_FOR = 50    # seconds: leave the rest for the next minute's run

# read_fields is 3kpiPost.py's, so both read the files the same way
_spec = importlib.util.spec_from_file_location("post3kpi", os.path.join(HERE, "3kpiPost.py"))
_post = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_post)
read_fields = _post.read_fields


def log(msg):
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(time.strftime("%Y-%m-%d %H:%M:%S ") + msg + "\n")


def endpoint_of(path):
    # 1764456123456789-000042-monster.txt
    return os.path.basename(path)[:-4].split("-", 2)[2]


def send(session, path):
    """'ok', 'bad' (refused for its content) or 'retry' (try again next run)."""
    endpoint = endpoint_of(path)
    data = read_fields(path)
    if not data:
        log(f"{endpoint}: {os.path.basename(path)} had nothing in it, skipped")
        return "ok"
    name = data.get("short") or data.get("room_short") or data.get("name") or data.get("character") or ""
    try:
        res = session.post(threekpi.url(endpoint), json=data, timeout=20)
    except requests.exceptions.RequestException as e:
        log(f"{endpoint} '{name}': {e} (will retry)")
        return "retry"
    log(f"{endpoint} '{name}': {res.status_code} {res.text[:300]}")
    if res.ok:
        return "ok"
    if res.status_code >= 500 or res.status_code in (401, 403, 408, 429):
        return "retry"
    return "bad"


def main():
    import fcntl
    os.makedirs(os.path.dirname(LOG), exist_ok=True)
    lock = open(os.path.join(threekpi.ROOT, "logs", "3kpiOutbox.lock"), "w")
    try:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        return 0  # the last run is still going

    session = requests.Session()
    session.headers.update(threekpi.headers())
    started = time.time()
    sent = 0
    for box in sorted(glob.glob(os.path.join(threekpi.ROOT, "logs", "*", "3kpi", "outbox"))):
        for path in sorted(glob.glob(os.path.join(box, "*-*-*.txt"))):
            if time.time() - started > RUN_FOR:
                return 0
            try:
                if time.time() - os.path.getmtime(path) < YOUNG:
                    break  # still being written; the ones after it wait too, to keep the order
            except FileNotFoundError:
                continue
            result = send(session, path)
            if result == "retry":
                return 1
            if result == "bad":
                failed = os.path.join(os.path.dirname(box), "failed")
                os.makedirs(failed, exist_ok=True)
                os.replace(path, os.path.join(failed, os.path.basename(path)))
            else:
                os.remove(path)
                sent += 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
