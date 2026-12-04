"""Compute the protocol's metrics (section 9) from runs/, pool/works.json and
judgements/judgements.csv. Writes analysis/metrics.csv and analysis/RESULTS.md.

Re-run after changing any grade:  python tools/compute_metrics.py
"""
import csv
import itertools
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
OUT = HERE / "analysis"
GAIN = {2: 3, 1: 1, 0: 0}
LABEL = {
    "B1": "Scite, Boolean", "B2": "Scite, keywords", "B3": "Scite, natural language",
    "B4": "Consensus, Boolean", "B5": "Consensus, keywords", "B6": "Consensus, natural language",
    "B7": "Undermind, hypothetical abstract", "D1": "Undermind deep search", "D2": "Consensus deep research",
}


def load():
    works = json.loads((HERE / "pool" / "works.json").read_text(encoding="utf-8"))
    grades = {r["work_id"]: int(r["grade"]) for r in csv.DictReader(open(HERE / "judgements" / "judgements.csv", encoding="utf-8"))}
    ranked = {}
    for wid, w in works.items():
        for run, ranks in w["found_by"].items():
            for r in ranks:
                ranked.setdefault(run, {})[r] = wid
    lists = {}
    for run, by_rank in ranked.items():
        seq, seen = [], set()
        for r in sorted(by_rank):
            wid = by_rank[r]
            seq.append(None if wid in seen else wid)  # later copies of a work score 0
            seen.add(wid)
        lists[run] = seq
    return works, grades, lists


def metrics(seq, grades, k):
    top = (seq + [None] * k)[:k]
    rel2 = sum(1 for w in top if w and grades[w] == 2)
    rel1 = sum(1 for w in top if w and grades[w] >= 1)
    R2 = sum(1 for g in grades.values() if g == 2)
    R1 = sum(1 for g in grades.values() if g >= 1)
    dcg = sum(GAIN[grades[w]] / math.log2(i + 2) for i, w in enumerate(top) if w)
    ideal = sorted((GAIN[g] for g in grades.values()), reverse=True)[:k]
    idcg = sum(g / math.log2(i + 2) for i, g in enumerate(ideal))
    return {"P": rel2 / k, "R": rel2 / R2, "nDCG": dcg / idcg, "P_len": rel1 / k, "R_len": rel1 / R1,
            "rel2": rel2}


def main():
    OUT.mkdir(exist_ok=True)
    works, grades, lists = load()
    runs = [r for r in LABEL if r in lists]
    R2 = sum(1 for g in grades.values() if g == 2)
    R1 = sum(1 for g in grades.values() if g >= 1)
    rows = []
    for run in runs:
        ks = [10, 20] if run.startswith("B") else [10, 20, 30, 40, 50, len(lists[run])]
        for k in sorted(set(ks)):
            m = metrics(lists[run], grades, k)
            rows.append({"run": run, "label": LABEL[run], "list_length": len(lists[run]), "k": k,
                         **{key: round(v, 3) if isinstance(v, float) else v for key, v in m.items()}})
    with open(OUT / "metrics.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)

    def sets(run, depth=None):
        seq = lists[run] if depth is None else lists[run][:depth]
        return {w for w in seq if w}

    scored = {r: sets(r, 20 if r.startswith("B") else None) for r in runs}
    rel = {w for w, g in grades.items() if g == 2}
    unique = {r: sorted((scored[r] & rel) - set().union(*(scored[o] for o in runs if o != r))) for r in runs}

    md = ["# Results", "",
          f"The pool has {len(works)} deduplicated works, with {R2} judged directly relevant (grade 2) and "
          f"{R1} at grade 1 or 2. Judgements are provisional LLM judgements (see judgements/README.md).", "",
          "Strict measures count grade 2 only. P = precision, R = recall against the pool's grade-2 works, "
          "nDCG uses gains 3/1/0. Positions past the end of a list count as non-relevant, which penalises short lists.", "",
          "## Basic searches and deep research at k = 10 and 20", "",
          "| Run | Condition | P@10 | P@20 | R@10 | R@20 | nDCG@10 | nDCG@20 | Lenient P@20 |",
          "|---|---|---|---|---|---|---|---|---|"]
    get = {(r["run"], r["k"]): r for r in rows}
    for run in runs:
        a, b = get[(run, 10)], get[(run, 20)]
        md.append(f"| {run} | {LABEL[run]} | {a['P']:.2f} | {b['P']:.2f} | {a['R']:.2f} | {b['R']:.2f} | "
                  f"{a['nDCG']:.3f} | {b['nDCG']:.3f} | {b['P_len']:.2f} |")
    md += ["", "## Deep research beyond rank 20", "",
           "| Run | List length | k | P@k | R@k | nDCG@k | Grade-2 works in top k |", "|---|---|---|---|---|---|---|"]
    for run in [r for r in runs if r.startswith("D")]:
        for row in [x for x in rows if x["run"] == run and x["k"] > 20]:
            md.append(f"| {run} | {row['list_length']} | {row['k']} | {row['P']:.2f} | {row['R']:.2f} | "
                      f"{row['nDCG']:.3f} | {row['rel2']} |")
    md += ["", "## Grade-2 works found by only one run", "",
           "Basic runs at depth 20, deep runs at full length.", ""]
    for run in runs:
        titles = "; ".join(f"{w} {works[w]['title'][:70]}" for w in unique[run]) or "none"
        md.append(f"- **{run}** ({len(unique[run])}): {titles}")

    md += ["", "## Overlap of top-20 work sets (Jaccard)", "", "| | " + " | ".join(runs) + " |",
           "|---" * (len(runs) + 1) + "|"]
    top20 = {r: sets(r, 20) for r in runs}
    for a in runs:
        cells = []
        for b in runs:
            j = len(top20[a] & top20[b]) / len(top20[a] | top20[b]) if top20[a] | top20[b] else 0
            cells.append(f"{j:.2f}")
        md.append(f"| {a} | " + " | ".join(cells) + " |")

    md += ["", "## Exploratory (not in the protocol): combining query types within one service", "",
           "Grade-2 works in the union of a service's top-20 lists, against the best single query type.", "",
           "| Service | Best single run (grade-2 in top 20) | Union of its query types | Union recall |",
           "|---|---|---|---|"]
    for svc, members in (("Scite", ["B1", "B2", "B3"]), ("Consensus", ["B4", "B5", "B6"])):
        best = max(members, key=lambda r: len(top20[r] & rel))
        union = set().union(*(top20[r] & rel for r in members))
        md.append(f"| {svc} | {best}: {len(top20[best] & rel)} | {len(union)} | {len(union) / R2:.2f} |")
    allbasic = set().union(*(top20[r] & rel for r in runs if r.startswith("B")))
    alldeep = set().union(*(scored[r] & rel for r in runs if r.startswith("D")))
    md += ["", f"All seven basic runs together (top 20 each): {len(allbasic)} of {R2} grade-2 works. "
           f"Both deep runs together (full lists): {len(alldeep)} of {R2}. "
           f"Grade-2 works found by basic runs but by neither deep run: {len(allbasic - alldeep)}; "
           f"found by a deep run but by no basic run: {len(alldeep - allbasic)}.", ""]
    # Sensitivity analyses (exploratory, not in the protocol)
    rules = {r["work_id"]: r["rule"] for r in csv.DictReader(open(HERE / "judgements" / "judgements.csv", encoding="utf-8"))}
    multi_stage = {w for w, g in grades.items() if rules[w] == "R1" and g == 1}
    alt = {w: (2 if w in multi_stage else g) for w, g in grades.items()}
    md += ["## Sensitivity (exploratory, not in the protocol)", "",
           f"**S1. Rule R1 reversed.** The {len(multi_stage)} multi-stage studies graded 1 under rule R1 are regraded 2 "
           f"(grade-2 works rise from {R2} to {sum(1 for g in alt.values() if g == 2)}).", "",
           "| Run | P@20 | R@20 | nDCG@20 | P@20 (R1 reversed) | R@20 (R1 reversed) | nDCG@20 (R1 reversed) |",
           "|---|---|---|---|---|---|---|"]
    for run in runs:
        a, b = metrics(lists[run], grades, 20), metrics(lists[run], alt, 20)
        md.append(f"| {run} | {a['P']:.2f} | {a['R']:.2f} | {a['nDCG']:.3f} | {b['P']:.2f} | {b['R']:.2f} | {b['nDCG']:.3f} |")
    d1 = json.loads((HERE / "runs" / "D1.json").read_text(encoding="utf-8"))
    key_to_work = {}
    for wid, w in works.items():
        for m in w["member_records"]:
            key_to_work[m["key"]] = wid
    by_key = {it["vendor_id"]: it for it in d1["items"]}
    seq, seen = [], set()
    for k in d1["summary_ranked_list_not_scored"]:
        it = by_key[k]
        wid = key_to_work.get(it["doi"]) or key_to_work.get("title:" + "".join(c for c in it["title"].lower() if c.isalnum()))
        seq.append(None if wid in seen else wid)
        seen.add(wid)
    m10, m20 = metrics(seq, grades, 10), metrics(seq, grades, 20)
    md += ["", f"**S2. D1 sensitivity using the {len(seq)}-paper ranking in Undermind's written summary.** "
           f"The primary analysis uses the {len(d1['items'])}-paper native score-ordered list. "
           f"P@10 {m10['P']:.2f}, P@20 {m20['P']:.2f}, R@20 {m20['R']:.2f}, nDCG@10 {m10['nDCG']:.3f}, "
           f"nDCG@20 {m20['nDCG']:.3f}.", ""]
    (OUT / "RESULTS.md").write_text("\n".join(md), encoding="utf-8")
    print("\n".join(md))


if __name__ == "__main__":
    main()
