#!/usr/bin/env python3
"""Cooking helper for modules/crafting/chef.tin.

  chef_learn.py pick <chef level>   produce you can cook at that level, best for chef progress first
  chef_learn.py report              every logged cook: progress gained and effects per ingredient set
  chef_learn.py next <chef level> [excluded|names] [in|stock|names] [--cxp]
                                    the next dish for chefauto, as "name time, name time", only from the
                                    produce in stock when that list is given; --cxp: only ingredients whose
                                    trivial is above the chef level (a dish gives chef progress only when
                                    both are, cooking.csv 2026-11-29)

Plant levels come from logs/farming.csv (Minimum/Trivial Skill of each plant farmed). The cookpot refuses an
ingredient whose minimum is above your chef level.
"""
import csv
import itertools
import os
import random
import sys
from collections import defaultdict

BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "logs")
FARM = os.path.join(BASE, "farming.csv")
COOK = os.path.join(BASE, "cooking.csv")


def read(path):
    if not os.path.exists(path):
        return []
    with open(path, newline="", errors="replace") as f:
        return list(csv.DictReader(f))


def plant_levels():
    levels = {}
    for r in read(FARM):
        lo, hi = (r.get("min") or "0"), (r.get("trivial") or "0")
        if lo.isdigit() and hi.isdigit() and int(lo) > 0:
            levels[r["plant"].lower()] = (int(lo), int(hi))
    return levels


def gain(r):
    try:
        a = int(r["level_before"]) * 100 + int(r["pct_before"])
        b = int(r["level_after"]) * 100 + int(r["pct_after"])
        return b - a
    except (KeyError, ValueError):
        return None


def ingredient_gains():
    out = defaultdict(list)
    for r in read(COOK):
        g = gain(r)
        if g is None or r.get("result") != "cooked":
            continue
        for item in (r.get("ingredients") or "").split("|"):
            name = item.split(" ", 1)[-1].strip()
            if name:
                out[name].append(g)
    return out


EXPLORE = 0.25
TIMES = [0, 5, 10, 15, 20, 25, 30]


def cooks():
    out = []
    for r in read(COOK):
        g = gain(r)
        if g is None or r.get("result") != "cooked":
            continue
        names = [i.split(" ", 1)[-1].strip() for i in (r.get("ingredients") or "").split("|") if i.strip()]
        times = [t for t in (r.get("times") or "").split("|") if t.strip()]
        out.append((tuple(sorted(names)), tuple(times), g, dict(zip(names, times))))
    return out


def next_cook(level, excluded, have=None, cxp=False, rng=random):
    levels = plant_levels()
    usable = sorted(n for n, (lo, hi) in levels.items()
                    if lo <= level and n not in excluded and (have is None or n in have)
                    and (not cxp or hi > level))
    if len(usable) < 2:
        return ""
    history = cooks()
    by_pair = defaultdict(list)
    by_ing = defaultdict(list)
    for pair, times, g, tmap in history:
        by_pair[pair].append((g, tmap))
        for n in pair:
            by_ing[n].append(g)
    overall = [g for _, _, g, _ in history]
    prior = (sum(overall) / len(overall) + 1) if overall else 1.0

    def guess(pair):
        if pair in by_pair:
            gs = [g for g, _ in by_pair[pair]]
            return sum(gs) / len(gs)
        parts = [sum(by_ing[n]) / len(by_ing[n]) if by_ing[n] else prior for n in pair]
        return sum(parts) / len(parts)

    def fresh(pair):
        return sum(1 for n in pair if levels[n][1] > level)

    pairs = [tuple(sorted(p)) for p in itertools.combinations(usable, 2)]
    untried = [p for p in pairs if p not in by_pair]
    if untried:
        best_fresh = max(fresh(p) for p in untried)
        pair = rng.choice([p for p in untried if fresh(p) == best_fresh])
    else:
        pair = max(pairs, key=lambda p: (guess(p), fresh(p), rng.random()))
    tried = by_pair.get(pair)
    if tried and rng.random() >= EXPLORE:
        g, tmap = max(tried, key=lambda x: x[0])
        times = [tmap.get(n, "10") for n in pair]
    elif rng.random() < EXPLORE:
        times = [str(t) for t in rng.sample(TIMES, len(pair))]
    else:
        times = ["10", "20"]
    return ", ".join(f"{n} {t}" for n, t in zip(pair, times))


def pick(level):
    levels = plant_levels()
    gains = ingredient_gains()
    usable = [(n, lo, hi) for n, (lo, hi) in levels.items() if lo <= level]
    if not usable:
        print(f"No farmed produce known at chef {level} or below yet (plant levels come from logs/farming.csv)")
        return

    def key(x):
        n, lo, hi = x
        g = gains.get(n)
        return (hi > level, sum(g) / len(g) if g else 0, hi, lo)

    print(f"Cookable at chef {level} (minimum <= {level}), most likely to give chef progress first:")
    for n, lo, hi in sorted(usable, key=key, reverse=True):
        g = gains.get(n)
        seen = f", {len(g)} cooks, avg +{sum(g) / len(g):.1f}%" if g else ""
        note = "" if hi > level else " (trivial at your level)"
        print(f"  {n}: min {lo}, trivial {hi}{note}{seen}")


def report():
    rows = [r for r in read(COOK)]
    if not rows:
        print("No cooks logged yet (logs/cooking.csv)")
        return
    sets = defaultdict(list)
    for r in rows:
        names = " + ".join(sorted(i.strip() for i in (r.get("ingredients") or "").split("|") if i.strip()))
        sets[names].append(r)
    for names, rs in sorted(sets.items()):
        gs = [g for g in (gain(r) for r in rs if r.get("result") == "cooked") if g is not None]
        fails = sum(1 for r in rs if r.get("result") != "cooked")
        eff = sorted({e.strip() for r in rs for e in (r.get("effects") or "").split("|") if e.strip()})
        line = f"{names}: {len(rs)} cooks"
        if gs:
            line += f", chef progress avg +{sum(gs) / len(gs):.1f}%"
        if fails:
            line += f", {fails} refused"
        if eff:
            line += f", effects: {'; '.join(eff)}"
        print(line)


if __name__ == "__main__":
    if len(sys.argv) >= 3 and sys.argv[1] == "pick" and sys.argv[2].isdigit():
        pick(int(sys.argv[2]))
    elif len(sys.argv) >= 3 and sys.argv[1] == "next" and sys.argv[2].isdigit():
        cxp = "--cxp" in sys.argv
        sys.argv = [a for a in sys.argv if a != "--cxp"]
        def names(arg):
            return {x.strip().lower() for x in arg.split("|") if x.strip()}
        excl = names(sys.argv[3]) if len(sys.argv) > 3 else set()
        have = names(sys.argv[4]) if len(sys.argv) > 4 else None
        print(next_cook(int(sys.argv[2]), excl, have, cxp))
    elif len(sys.argv) >= 2 and sys.argv[1] == "report":
        report()
    else:
        print(__doc__.strip())
