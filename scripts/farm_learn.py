#!/usr/bin/env python3
"""Learns from logs/farming.csv (modules/crafting/farming/engine.tin).

  farm_learn.py pick <plant>      strategy for a plant with no recipe: learned, max, mid, wet or low; a plant
                                  never harvested rotates through them, fewest plots first
  farm_learn.py recipe_ok <plant> "no" once its recipe has 5+ finished plots and no harvest, else "yes"
  farm_learn.py targets [--no-explore] <plant>
                                  the plant's learned targets, one "name value" a line, with a step or two off them to
                                  explore (one in four plots, two steps on a plant that hasn't grown well yet)
  farm_learn.py report [plant]    plots per strategy, and the learned targets
  farm_learn.py messages          growth messages ranked by the harvest quality they show up in
  farm_learn.py migrate           add the post-pour columns to an older log

Each round row holds the soil after the round (before pouring) and, when the engine looked again after
pouring, the soil the plant sees at the next round (post_*). The next row's growth message says how that went.
A growth round scores 1 plus its message's strength (better messages show up in better harvests), so the
targets lean toward the soil that gave the strong messages.
"""
import csv
import os
import random
import re
import sys
from collections import defaultdict

LOG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "logs", "farming.csv")
ENGINE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "modules", "crafting", "farming", "engine.tin")
STRATEGIES = ["max", "mid", "wet", "low"]
RECIPE_DROP = 5
QUALITY = {"legendary": 4, "superior": 3, "good": 2, "average": 1, "poor": 0}
LOOKS = ["dark", "gold", "white", "glisten", "water", "bugs", "weeds", "mushrooms"]
TOOLS = ["oximeter", "hygrometer", "nutri1", "nutri2", "nutri3", "nutri4", "contri1", "contri2", "contri3", "contri4"]
FED = LOOKS + ["oximeter"]
LIMITS = ["nutri1", "nutri2", "nutri3", "nutri4", "contri1", "contri2", "contri3", "contri4"]
ENGINE_NAME = {f"nutri{i}": f"nutriometer_{i}" for i in range(1, 5)}
ENGINE_NAME.update({f"contri{i}": f"contristometer_{i}" for i in range(1, 5)})
TOP = {"oximeter": 8, "hygrometer": 7, "nutri1": 6, "nutri2": 6, "nutri3": 6, "nutri4": 6,
       "contri1": 9, "contri2": 9, "contri3": 9, "contri4": 9}
POST = ["post_" + r for r in LOOKS]
SCORE = {"grow": 1, "neutral": 0, "shrink": -1, "death": -2, "harvest": 1}
MIN_GROWS = 5
MIN_RATE = 0.3
EXPLORE_CHANCE = 0.25
STRENGTH_PRIOR = 3
STRENGTH_CAP = 0.5


def rows():
    if not os.path.exists(LOG):
        return []
    with open(LOG, newline="", errors="replace") as f:
        return list(csv.DictReader(f))


def plots(data=None):
    out = []
    cur = None
    for r in data if data is not None else rows():
        msg = (r.get("msg") or "").split()
        if r.get("event") == "round" and msg and msg[0] == "start":
            if len(msg) > 2 and msg[1] == "explore":
                strategy = msg[2]
            elif len(msg) > 1 and msg[1] == "recipe":
                strategy = "recipe"
            else:
                strategy = "mid"
            cur = {"plant": r["plant"], "strategy": strategy, "rows": [r], "end": None, "grow": 0, "rounds": 0}
            out.append(cur)
            continue
        if cur is None or r.get("plant") != cur["plant"]:
            continue
        cur["rows"].append(r)
        if r.get("event") == "round" and "explore" in msg[:-1]:
            cur["strategy"] = msg[msg.index("explore") + 1]
        if r.get("event") == "round" and msg:
            cur["rounds"] += 1
            cur["grow"] += msg[0] == "grow"
        elif r.get("event") == "harvest":
            cur["end"] = (r.get("result") or "").split(" ")[0].lower()
            cur = None
        elif r.get("event") == "death":
            cur["end"] = "death"
            cur = None
    return out


def level(r, name):
    for key in ("post_" + name, name):
        v = (r.get(key) or "").strip()
        if v.isdigit() and int(v) > 0:
            return int(v)
    return 0


def message_stats(data=None):
    """Per growth message id: the qualities of the harvested plots it showed up in."""
    seen = defaultdict(list)
    for p in plots(data):
        if p["end"] is None or p["end"] == "death":
            continue
        q = QUALITY.get(p["end"], 1)
        for r in p["rows"]:
            msg = (r.get("msg") or "").split()
            if r.get("event") == "round" and len(msg) > 1 and msg[0] == "grow":
                seen[msg[1]].append(q)
    return seen


def strengths(data=None):
    """Growth message id -> how much better than average its harvests were, shrunk toward 0 when rare."""
    seen = message_stats(data)
    allq = [q for qs in seen.values() for q in qs]
    if not allq:
        return {}
    mean = sum(allq) / len(allq)
    out = {}
    for m, qs in seen.items():
        v = (sum(qs) + STRENGTH_PRIOR * mean) / (len(qs) + STRENGTH_PRIOR) - mean
        out[m] = max(-STRENGTH_CAP, min(STRENGTH_CAP, v))
    return out


def examples(plant, data=None, strength=None):
    """(soil the plant saw, score of what happened) for every round of the plant's plots."""
    if strength is None:
        strength = strengths(data)
    out = []
    for p in plots(data):
        if p["plant"] != plant:
            continue
        rs = p["rows"]
        for a, b in zip(rs, rs[1:]):
            if a.get("event") != "round":
                continue
            msg = (b.get("msg") or "").split()
            if b.get("event") == "round":
                kind = msg[0] if msg else ""
            else:
                kind = b.get("event")
            if kind not in SCORE:
                continue
            score = SCORE[kind]
            if kind == "grow" and len(msg) > 1:
                score += strength.get(msg[1], 0)
            soil = {n: level(a, n) for n in LOOKS + TOOLS}
            out.append((soil, score))
    return out


def learn(plant, data=None):
    ex = examples(plant, data)
    grows = sum(1 for _, s in ex if s > 0)
    targets = {}
    ranges = {}
    for name in LOOKS + TOOLS:
        by = defaultdict(list)
        for soil, s in ex:
            if soil[name]:
                by[soil[name]].append(s)
        if not by:
            continue
        seen_grow = [v for v, ss in by.items() if any(x > 0 for x in ss)]
        if not seen_grow:
            continue
        best = max(by, key=lambda v: (sum(by[v]) / len(by[v]), sum(1 for x in by[v] if x > 0), len(by[v])))
        targets[name] = best
        ranges[name] = (min(seen_grow), max(seen_grow))
    return {"targets": targets, "ranges": ranges, "grows": grows, "rounds": len(ex)}


def tried(plant, name, value, data=None):
    return sum(1 for soil, _ in examples(plant, data) if soil.get(name) == value)


def confident(info):
    return info["grows"] >= MIN_GROWS and info["grows"] >= MIN_RATE * max(info["rounds"], 1)


def targets_line(plant, explore=True, rng=random):
    info = learn(plant)
    t = {k: v for k, v in info["targets"].items() if k in FED}
    if not t:
        return ""
    if not explore and not confident(info):
        return ""
    nudges = 0
    if explore:
        nudges = (1 if rng.random() < EXPLORE_CHANCE else 0) if confident(info) else 2
    notes = []
    for _ in range(nudges):
        options = []
        for name, v in t.items():
            if any(n.startswith(name) for n in notes):
                continue
            for step in (-1, 1):
                nv = v + step
                if 1 <= nv <= TOP.get(name, 4):
                    options.append((tried(plant, name, nv), name, nv, step))
        if not options:
            break
        least = min(o[0] for o in options)
        _, name, nv, step = rng.choice([o for o in options if o[0] == least])
        t[name] = nv
        notes.append(f"{name}{'+' if step > 0 else '-'}1")
    lines = [f"{k} {v}" for k, v in sorted(t.items())] + [f"grows {info['grows']}"]
    lines += [f"{ENGINE_NAME[k]} {info['ranges'][k][1]}" for k in LIMITS if k in info["ranges"]]
    if notes:
        lines.append("explore " + " ".join(notes))
    return "\n".join(lines)


def strategy_stats(plant):
    s = defaultdict(lambda: {"plots": 0, "harvests": 0, "best": -1, "grow": 0, "rounds": 0})
    for p in plots():
        if p["plant"] != plant or p["end"] is None:
            continue
        t = s[p["strategy"]]
        t["plots"] += 1
        t["grow"] += p["grow"]
        t["rounds"] += p["rounds"]
        if p["end"] != "death":
            t["harvests"] += 1
            t["best"] = max(t["best"], QUALITY.get(p["end"], 1))
    return s


def pick(plant):
    s = strategy_stats(plant)
    names = STRATEGIES + ["learned"]
    best = max(names, key=lambda n: (s[n]["best"], s[n]["harvests"]))
    if s[best]["best"] >= QUALITY["superior"]:
        return best
    info = learn(plant)
    if sum(t["harvests"] for t in list(s.values())) == 0:
        options = STRATEGIES + (["learned"] if info["targets"] else [])
        return min(options, key=lambda n: (s[n]["plots"], options.index(n)))
    if confident(info):
        return "learned"
    for name in STRATEGIES:
        if s[name]["plots"] == 0:
            return name
    return "learned" if info["targets"] else "max"


def recipe_ok(plant):
    t = strategy_stats(plant).get("recipe")
    return not (t and t["plots"] >= RECIPE_DROP and t["harvests"] == 0)


def report(only=None):
    names = sorted({p["plant"] for p in plots()})
    for plant in names:
        if only and plant != only:
            continue
        s = strategy_stats(plant)
        parts = [f"{n}: {t['harvests']}/{t['plots']} harvested, {t['grow']}/{t['rounds']} growth rounds"
                 for n, t in sorted(s.items())]
        print(f"{plant}: " + ("; ".join(parts) if parts else "no finished plots"))
        info = learn(plant)
        if info["targets"]:
            def line(names):
                return ", ".join(f"{k} {info['targets'][k]} (grew {info['ranges'][k][0]}-{info['ranges'][k][1]})"
                                 for k in names if k in info["targets"])
            print(f"  learned from {info['rounds']} rounds, {info['grows']} grew: {line(sorted(FED))}")
            limits = ", ".join(f"{k} {info['ranges'][k][1]}" for k in LIMITS if k in info["ranges"])
            if limits:
                print(f"  limits (highest it grew at): {limits}")
            tools = line([n for n in TOOLS if n not in FED and n not in LIMITS])
            if tools:
                print(f"  tools (not fed): {tools}")


def message_texts():
    texts = {}
    if not os.path.exists(ENGINE):
        return texts
    pattern = None
    for ln in open(ENGINE, errors="replace"):
        m = re.match(r"#action \{(.*?)%\*\} \{", ln)
        if m:
            pattern = m.group(1).replace("%*", "X")
            continue
        m = re.match(r"\s*do_grow_message (\d+)", ln)
        if m and pattern:
            texts[m.group(1)] = pattern
        pattern = None if not ln.strip().startswith("#action") else pattern
    return texts


def messages():
    seen = message_stats()
    st = strengths()
    texts = message_texts()
    names = {v: k for k, v in QUALITY.items()}
    print("id  harvests  avg quality  strength  message")
    for m in sorted(st, key=lambda m: (-st[m], -len(seen[m]))):
        qs = seen[m]
        avg = sum(qs) / len(qs)
        print(f"{m:>3}  {len(qs):8}  {avg:4.2f} {names.get(round(avg), ''):9} {st[m]:+.2f}  {texts.get(m, '')[:60]}")


def migrate():
    data = rows()
    if not data:
        return
    with open(LOG, newline="") as f:
        header = next(csv.reader(f))
    if all(c in header for c in POST):
        print("already has the post-pour columns")
        return
    new = header + [c for c in POST if c not in header]
    with open(LOG, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=new, lineterminator="\n")
        w.writeheader()
        for r in data:
            w.writerow({k: r.get(k, "") for k in new})
    print(f"added {len(new) - len(header)} columns to {len(data)} rows")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    arg = " ".join(sys.argv[2:])
    if cmd == "pick" and arg:
        print(pick(arg))
    elif cmd == "targets" and arg:
        if arg.startswith("--no-explore "):
            print(targets_line(arg[len("--no-explore "):], explore=False))
        else:
            print(targets_line(arg))
    elif cmd == "report":
        report(arg or None)
    elif cmd == "recipe_ok" and arg:
        print("yes" if recipe_ok(arg) else "no")
    elif cmd == "messages":
        messages()
    elif cmd == "migrate":
        migrate()
    else:
        print(__doc__.strip())
