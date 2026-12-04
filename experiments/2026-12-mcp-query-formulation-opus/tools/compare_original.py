"""POST HOC: compare this replication with the original run in
experiments/2026-12-mcp-query-formulation/. Written after the replication's judgements and
metrics were committed. Prints the figures used in analysis/COMPARISON.md.

Works are matched across the two pools when any member record of one shares a record key
(normalised DOI, or "title:" + normalised title) or a normalised title with any member record
of the other.
"""
import csv
import json
import math
import re
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
ORIG = HERE.parent / "2026-12-mcp-query-formulation"
RUNS = ["B1", "B2", "B3", "B4", "B5", "B6", "B7", "D1", "D2"]


def nt(t):
    return re.sub(r"[^a-z0-9]", "", (t or "").lower())


def load(base):
    works = json.loads((base / "pool" / "works.json").read_text(encoding="utf-8"))
    grades = {r["work_id"]: int(r["grade"]) for r in csv.DictReader(open(base / "judgements" / "judgements.csv", encoding="utf-8"))}
    rules = {r["work_id"]: r["rule"] for r in csv.DictReader(open(base / "judgements" / "judgements.csv", encoding="utf-8"))}
    keys = {}
    for wid, w in works.items():
        ks = set()
        for m in w["member_records"]:
            ks.add(m["key"])
            ks.add("title:" + nt(m["title"]))
        keys[wid] = ks
    lists = {}
    for wid, w in works.items():
        for run, ranks in w["found_by"].items():
            for r in ranks:
                lists.setdefault(run, {})[r] = wid
    seqs = {run: [d[r] for r in sorted(d)] for run, d in lists.items()}
    metrics = {(r["run"], int(r["k"])): r for r in csv.DictReader(open(base / "analysis" / "metrics.csv", encoding="utf-8"))}
    return works, grades, rules, keys, seqs, metrics


def kappa(pairs, weighted):
    cats = [0, 1, 2]
    n = len(pairs)
    obs = Counter(pairs)
    pa = Counter(a for a, _ in pairs)
    pb = Counter(b for _, b in pairs)
    w = (lambda i, j: 1 - abs(i - j) / 2) if weighted else (lambda i, j: 1.0 if i == j else 0.0)
    po = sum(w(i, j) * obs[(i, j)] for i in cats for j in cats) / n
    pe = sum(w(i, j) * pa[i] * pb[j] for i in cats for j in cats) / (n * n)
    return (po - pe) / (1 - pe)


def main():
    rw, rg, rr, rk, rs, rm = load(HERE)
    ow, og, orr, ok, os_, om = load(ORIG)
    # match works
    index = {}
    for wid, ks in ok.items():
        for k in ks:
            index.setdefault(k, set()).add(wid)
    match = {}
    for wid, ks in rk.items():
        hits = set().union(*(index.get(k, set()) for k in ks))
        if hits:
            match[wid] = sorted(hits)
    multi = {k: v for k, v in match.items() if len(v) > 1}
    rep2orig = {k: v[0] for k, v in match.items()}
    shared = len(rep2orig)
    orig_matched = set(rep2orig.values())
    print(f"Replication pool {len(rw)}, original pool {len(ow)}, shared {shared}, "
          f"replication only {len(rw) - shared}, original only {len(ow) - len(orig_matched)}; "
          f"one-to-many matches: {multi}")
    print("Replication-only works:")
    for wid in rw:
        if wid not in rep2orig:
            print(f"  {wid} g{rg[wid]} {rw[wid]['title'][:90]} {list(rw[wid]['found_by'])}")
    print("Original-only works:")
    for wid in ow:
        if wid not in orig_matched:
            print(f"  {wid} g{og[wid]} {ow[wid]['title'][:90]} {list(ow[wid]['found_by'])}")

    # judge agreement
    pairs = [(og[rep2orig[w]], rg[w]) for w in rep2orig]
    ct = Counter(pairs)
    print("\nCross-tab (rows original grade, columns replication grade):")
    for i in (2, 1, 0):
        print(f"  {i}: " + "  ".join(f"{ct[(i, j)]:3d}" for j in (2, 1, 0)) + f"   total {sum(ct[(i, j)] for j in (0, 1, 2))}")
    print("  col totals: " + "  ".join(str(sum(ct[(i, j)] for i in (0, 1, 2))) for j in (2, 1, 0)))
    agree = sum(1 for a, b in pairs if a == b) / len(pairs)
    print(f"Agreement {agree:.3f} ({sum(1 for a, b in pairs if a == b)}/{len(pairs)}); "
          f"kappa {kappa(pairs, False):.3f}; linear weighted kappa {kappa(pairs, True):.3f}")
    print("All disagreements:")
    for w in sorted(rep2orig):
        o = rep2orig[w]
        if og[o] != rg[w]:
            flag = "  **2 levels**" if abs(og[o] - rg[w]) == 2 else ""
            print(f"  rep {w} / orig {o}: orig {og[o]} ({orr[o]}) rep {rg[w]} ({rr[w]}) {rw[w]['title'][:80]}{flag}")

    # ranking stability: map original ids into replication space via the match
    orig2rep = {}
    for r, o in rep2orig.items():
        orig2rep.setdefault(o, r)
    print("\nRanking stability (Jaccard of work sets):")
    for run in RUNS:
        a20 = set(rs[run][:20])
        b20 = {orig2rep.get(w, "orig:" + w) for w in os_[run][:20]}
        line = f"  {run}: top-20 {len(a20 & b20) / len(a20 | b20):.2f} ({len(a20 & b20)} shared)"
        if run.startswith("D"):
            a = set(rs[run])
            b = {orig2rep.get(w, "orig:" + w) for w in os_[run]}
            line += f"; full lists {len(a & b) / len(a | b):.2f} ({len(a & b)} shared; lengths {len(rs[run])} vs {len(os_[run])})"
        same_order = [orig2rep.get(w, "orig:" + w) for w in os_[run][:20]] == rs[run][:20]
        line += "; identical top-20 order" if same_order else ""
        print(line)

    print("\nMetrics side by side (original / replication):")
    for run in RUNS:
        o, r = om[(run, 20)], rm[(run, 20)]
        print(f"  {run}: P@20 {o['P']} / {r['P']}; R@20 {o['R']} / {r['R']}; nDCG@20 {o['nDCG']} / {r['nDCG']}")


if __name__ == "__main__":
    main()
