"""Build the deduplicated judging pool from runs/*.json (protocol sections 6 and 7).

Records are grouped into works by:
  1. identical normalised DOI;
  2. identical normalised title (catches preprint and published versions with the same title);
  3. the manual version merges listed in MANUAL_MERGES, each with a reason, for versions
     whose titles differ. These are also written to pool/merges.md.

Outputs:
  pool/works.json      work id -> canonical metadata, member records, runs that found it
  pool/merges.md       every group with more than one distinct record
  pool/blind_pool.csv  works in shuffled order (seed 20261204), without run labels, for judging
"""
import csv
import json
import random
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
RUNS = HERE / "runs"
POOL = HERE / "pool"
BASIC_DEPTH = 20
SEED = 20261204

# Pairs of DOIs that are versions of one study but whose titles differ.
MANUAL_MERGES = [
    ("10.48550/arxiv.2602.00005", "10.18653/v1/2026.eacl-long.68",
     "AutoBool: arXiv preprint and EACL 2026 paper, same authors (Wang, Scells, Koopman, Zuccon) and same abstract"),
    ("10.48550/arxiv.2302.03495", "10.1145/3539618.3591703",
     "Can ChatGPT Write a Good Boolean Query: arXiv preprint and SIGIR 2023 paper, same authors and title"),
    ("10.2196/52597", "10.1101/2023.08.07.23293769",
     "LLMs and Empathy: medRxiv preprint and JMIR 2024 review, same authors (Sorin, Brin, Barash)"),
    ("10.20396/rdbci.v23i00.8678378",
     "title:artificialintelligenceinbibliographicsearchesinscientificdatabasescomparingsearchexpressionsinchatgptcopilotandgemini",
     "Picalho, de Oliveira and Cativelli: Portuguese-language article and an English-titled record of the same study, "
     "same authors and same abstract content"),
]


SUP_FILE = Path(__file__).resolve().parent.parent / "pool" / "supplementary_evidence.json"
SUP = json.loads(SUP_FILE.read_text(encoding="utf-8")) if SUP_FILE.exists() else {}


def norm_title(t):
    return re.sub(r"[^a-z0-9]", "", (t or "").lower())


def main():
    POOL.mkdir(exist_ok=True)
    runs = {}
    for f in sorted(RUNS.glob("*.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        depth = BASIC_DEPTH if d["run_id"].startswith("B") else len(d["items"])
        runs[d["run_id"]] = d["items"][:depth]

    # union-find over record keys
    parent = {}

    def key(item):
        return item["doi"] or "title:" + norm_title(item["title"])

    def find(x):
        parent.setdefault(x, x)
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(a, b):
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[max(ra, rb)] = min(ra, rb)

    records = {}
    by_title = {}
    for run, items in runs.items():
        for it in items:
            k = key(it)
            find(k)
            if k not in records or len(it.get("abstract") or "") > len(records[k].get("abstract") or ""):
                records[k] = it  # keep the copy with the fullest abstract
            nt = norm_title(it["title"])
            if nt in by_title:
                union(k, by_title[nt])
            else:
                by_title[nt] = k
    for a, b, _ in MANUAL_MERGES:
        if a in parent and b in parent:
            union(a, b)

    groups = {}
    for k in records:
        groups.setdefault(find(k), []).append(k)

    # stable work ids: order of first appearance across runs in run-id order
    order = []
    for run, items in runs.items():
        for it in items:
            g = find(key(it))
            if g not in order:
                order.append(g)
    work_of = {g: f"W{n:03d}" for n, g in enumerate(order, 1)}

    works = {}
    for g in order:
        members = groups[g]
        # canonical record: prefer a non-preprint DOI with the longest abstract
        def score(k):
            r = records[k]
            pre = bool(re.match(r"10\.(48550|1101|21203)/", r["doi"] or ""))
            return (not pre, len(r.get("abstract") or ""))
        canon = records[max(members, key=score)]
        abstract = max((records[k].get("abstract") or "" for k in members), key=len)
        evidence_note = "abstract"
        if len(abstract) < 150:
            extra = next((SUP[k] for k in members if k in SUP), None)
            if extra:
                abstract, evidence_note = extra["text"], "supplementary: " + extra["source"]
            else:
                evidence_note = "title only: no abstract returned by any service or by the supplementary lookups"
        found = {}
        for run, items in runs.items():
            for it in items:
                if find(key(it)) == g:
                    found.setdefault(run, []).append(it["rank"])
        works[work_of[g]] = {"title": canon["title"], "year": canon["year"], "doi": canon["doi"],
                             "member_records": [{"key": k, "title": records[k]["title"]} for k in members],
                             "abstract": abstract, "evidence": evidence_note, "found_by": found}

    (POOL / "works.json").write_text(json.dumps(works, ensure_ascii=False, indent=2), encoding="utf-8")

    lines = ["# Merged records", "",
             "Works with more than one distinct record (different DOI or title), and the rule that merged them.", ""]
    manual = {frozenset((a, b)): why for a, b, why in MANUAL_MERGES}
    for wid, w in works.items():
        if len(w["member_records"]) > 1:
            keys = [m["key"] for m in w["member_records"]]
            why = next((v for s, v in manual.items() if s <= set(keys)), "identical normalised title")
            lines.append(f"- **{wid}** ({why})")
            for m in w["member_records"]:
                lines.append(f"  - `{m['key']}`: {m['title']}")
    dup_runs = [(wid, run, ranks) for wid, w in works.items() for run, ranks in w["found_by"].items() if len(ranks) > 1]
    lines += ["", "## Runs that returned more than one version of the same work", ""]
    lines += [f"- {run}: {wid} at ranks {ranks} (later ranks score 0, protocol section 7)" for wid, run, ranks in dup_runs] or ["- None"]
    (POOL / "merges.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    ids = list(works)
    random.Random(SEED).shuffle(ids)
    with open(POOL / "blind_pool.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["work_id", "title", "year", "doi", "evidence", "abstract"])
        for wid in ids:
            x = works[wid]
            w.writerow([wid, x["title"], x["year"], x["doi"], x["evidence"], x["abstract"]])
    print(f"{sum(len(v) for v in runs.values())} records -> {len(records)} distinct records -> {len(works)} works")


if __name__ == "__main__":
    main()
