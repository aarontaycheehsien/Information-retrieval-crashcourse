"""POST HOC: compare the original MCP query formulation experiment with its two replications.

Reads the three experiment folders straight from git, at the commits pinned in SOURCES, so the
figures can be rebuilt without merging the branches that hold them. Fetch them first:

    git fetch origin codex-mcp-replication ccr-049bc709-cmntmo
    python experiments/2026-12-mcp-query-formulation-three-way/tools/three_way_compare.py

Prints every figure used in ../COMPARISON.md and writes ../analysis/common_qrels_metrics.csv.

Matching: works from the three pools are joined when any of their member records share a
normalised DOI or a normalised title (Unicode decomposition, case folding, letters and digits
only). The script stops if a joined cluster holds two works from the same pool.

Scoring is copied from tools/compute_metrics.py in the original folder: strict P and R count
grade 2 only, nDCG uses gains 3/1/0, a later copy of a work in one list scores 0, and positions
past the end of a list count as non-relevant.
"""
import csv
import json
import math
import re
import subprocess
import sys
import unicodedata
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
REPO = HERE.parent.parent

SOURCES = {
    # name: (commit, folder)
    "Original": ("9f9ec9796cf6e9ca17d3fb879431158647d18fc7", "experiments/2026-12-mcp-query-formulation"),
    "Codex": ("cab6f76c1de345570b6c098bd8d4aaa25f609593", "experiments/2026-12-mcp-query-formulation-codex"),
    "Opus": ("9f9ec9796cf6e9ca17d3fb879431158647d18fc7", "experiments/2026-12-mcp-query-formulation-opus"),
}
NAMES = list(SOURCES)
RUNS = ["B1", "B2", "B3", "B4", "B5", "B6", "B7", "D1", "D2"]
LABEL = {
    "B1": "Scite, Boolean", "B2": "Scite, keywords", "B3": "Scite, natural language",
    "B4": "Consensus, Boolean", "B5": "Consensus, keywords", "B6": "Consensus, natural language",
    "B7": "Undermind, hypothetical abstract", "D1": "Undermind deep search", "D2": "Consensus deep research",
}
GAIN = {2: 3, 1: 1, 0: 0}


def git_show(commit, path):
    out = subprocess.run(["git", "-C", str(REPO), "show", f"{commit}:{path}"], capture_output=True)
    if out.returncode:
        sys.exit(f"Cannot read {commit[:7]}:{path}. Fetch the branches first (see the docstring).")
    return out.stdout.decode("utf-8")


def norm_title(t):
    t = unicodedata.normalize("NFKD", t or "").casefold()
    return re.sub(r"[^a-z0-9]", "", t)


def norm_doi(d):
    d = (d or "").strip().lower()
    return re.sub(r"^(https?://(dx\.)?doi\.org/|doi:)", "", d)


def load(name):
    commit, folder = SOURCES[name]
    works = json.loads(git_show(commit, f"{folder}/pool/works.json"))
    grades = {r["work_id"]: int(r["grade"]) for r in csv.DictReader(git_show(commit, f"{folder}/judgements/judgements.csv").splitlines())}
    metrics = {(r["run"], int(r["k"])): r for r in csv.DictReader(git_show(commit, f"{folder}/analysis/metrics.csv").splitlines())}
    by_rank = defaultdict(dict)
    for wid, w in works.items():
        for run, ranks in w["found_by"].items():
            for r in ranks:
                by_rank[run][r] = wid
    lists = {run: [d[r] for r in sorted(d)] for run, d in by_rank.items()}
    return {"works": works, "grades": grades, "metrics": metrics, "lists": lists}


def keys_of(work):
    ks = set()
    for m in work["member_records"]:
        k = m["key"]
        ks.add("title:" + norm_title(k[6:]) if k.startswith("title:") else "doi:" + norm_doi(k))
        ks.add("title:" + norm_title(m["title"]))
    if work.get("doi"):
        ks.add("doi:" + norm_doi(work["doi"]))
    ks.discard("title:")
    ks.discard("doi:")
    return ks


def cluster(data):
    """Union-find over (pool, work id) nodes joined by shared keys."""
    parent = {}

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    owner = {}
    for name in NAMES:
        for wid, w in data[name]["works"].items():
            node = (name, wid)
            parent[node] = node
            for k in keys_of(w):
                if k in owner:
                    parent[find(node)] = find(owner[k])
                else:
                    owner[k] = node
    groups = defaultdict(list)
    for node in parent:
        groups[find(node)].append(node)
    cid = {}
    clusters = {}
    for i, members in enumerate(sorted(groups.values(), key=lambda m: sorted(m)), 1):
        c = f"C{i:03d}"
        per = Counter(n for n, _ in members)
        if max(per.values()) > 1:
            sys.exit(f"Ambiguous cluster {c}: {members}")
        clusters[c] = {n: w for n, w in members}
        for node in members:
            cid[node] = c
    return clusters, cid


def seq_to_clusters(seq, name, cid):
    out, seen = [], set()
    for wid in seq:
        c = cid[(name, wid)]
        out.append(None if c in seen else c)
        seen.add(c)
    return out


def score(seq, grades, k):
    """Same arithmetic as compute_metrics.metrics(); seq holds ids or None."""
    top = (seq + [None] * k)[:k]
    rel2 = sum(1 for w in top if w and grades[w] == 2)
    rel1 = sum(1 for w in top if w and grades[w] >= 1)
    R2 = sum(1 for g in grades.values() if g == 2)
    dcg = sum(GAIN[grades[w]] / math.log2(i + 2) for i, w in enumerate(top) if w)
    ideal = sorted((GAIN[g] for g in grades.values()), reverse=True)[:k]
    idcg = sum(g / math.log2(i + 2) for i, g in enumerate(ideal))
    return {"P": rel2 / k, "R": rel2 / R2, "nDCG": dcg / idcg, "P_len": rel1 / k, "rel2": rel2}


def dedup_own(seq):
    out, seen = [], set()
    for w in seq:
        out.append(None if w in seen else w)
        seen.add(w)
    return out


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


def fleiss(rows):
    """rows: list of tuples of grades, same number of raters per row."""
    cats = [0, 1, 2]
    n = len(rows[0])
    N = len(rows)
    counts = [Counter(r) for r in rows]
    P_i = [(sum(c[k] ** 2 for k in cats) - n) / (n * (n - 1)) for c in counts]
    p_j = [sum(c[k] for c in counts) / (N * n) for k in cats]
    Pbar = sum(P_i) / N
    Pe = sum(p ** 2 for p in p_j)
    return (Pbar - Pe) / (1 - Pe)


def jac(a, b):
    return len(a & b) / len(a | b) if a | b else 1.0


def main():
    data = {n: load(n) for n in NAMES}
    clusters, cid = cluster(data)
    p = print

    # 0. Check that the copied scoring reproduces each folder's committed metrics.csv.
    mismatches = 0
    for n in NAMES:
        d = data[n]
        for (run, k), row in d["metrics"].items():
            m = score(dedup_own(d["lists"][run]), d["grades"], k)
            for key in ("P", "R", "nDCG", "rel2"):
                if abs(float(row[key]) - m[key]) > 0.0015:
                    mismatches += 1
                    p(f"MISMATCH {n} {run} k={k} {key}: csv {row[key]} recomputed {m[key]:.3f}")
    p(f"## 0. Check: recomputed metrics differ from the committed metrics.csv files in {mismatches} cells\n")

    # 1. Pool overlap
    p("## 1. Pool overlap\n")
    for n in NAMES:
        g = Counter(data[n]["grades"].values())
        lens = {r: len(data[n]["lists"][r]) for r in ("D1", "D2")}
        p(f"{n}: {len(data[n]['works'])} works; grades 2/1/0 = {g[2]}/{g[1]}/{g[0]}; D1 length {lens['D1']}, D2 length {lens['D2']}")
    pattern = Counter(tuple(n in clusters[c] for n in NAMES) for c in clusters)
    p(f"\nUnion: {len(clusters)} works")
    for pat, cnt in sorted(pattern.items(), key=lambda x: -x[1]):
        p(f"  in {' + '.join(n for n, b in zip(NAMES, pat) if b)}: {cnt}")
    for a, b in combinations(NAMES, 2):
        sa = {c for c in clusters if a in clusters[c]}
        sb = {c for c in clusters if b in clusters[c]}
        p(f"  {a} and {b}: {len(sa & sb)} shared, Jaccard {jac(sa, sb):.3f}")

    # Which runs contributed works not in all three pools?
    p("\nWorks missing from at least one pool, by the runs (any replicate) that found them:")
    src = Counter()
    for c, mem in clusters.items():
        if len(mem) < 3:
            runs = set()
            for n, wid in mem.items():
                runs |= set(data[n]["works"][wid]["found_by"])
            src[" ".join(sorted(runs))] += 1
    for k, v in src.most_common():
        p(f"  {k}: {v}")

    # 2. Judge agreement
    p("\n## 2. Judge agreement\n")
    G = {c: {n: data[n]["grades"][w] for n, w in mem.items()} for c, mem in clusters.items()}
    for a, b in combinations(NAMES, 2):
        pairs = [(G[c][a], G[c][b]) for c in G if a in G[c] and b in G[c]]
        agree = sum(1 for x, y in pairs if x == y)
        two = sum(1 for x, y in pairs if abs(x - y) == 2)
        p(f"{a} vs {b}: n={len(pairs)}, exact {agree} ({agree / len(pairs):.1%}), "
          f"kappa {kappa(pairs, False):.3f}, linear weighted {kappa(pairs, True):.3f}, two-grade gaps {two}")
    triples = [tuple(G[c][n] for n in NAMES) for c in G if len(G[c]) == 3]
    unanimous = sum(1 for t in triples if len(set(t)) == 1)
    p(f"All three judges: n={len(triples)}, unanimous {unanimous} ({unanimous / len(triples):.1%}), "
      f"Fleiss kappa {fleiss(triples):.3f}")
    p("\nWorks whose grades differ between judges (Original/Codex/Opus, '-' = not in that pool):")
    for c in sorted(G):
        if len(set(G[c].values())) > 1:
            any_n, any_w = next(iter(clusters[c].items()))
            title = data[any_n]["works"][any_w]["title"]
            p(f"  {c} {'/'.join(str(G[c].get(n, '-')) for n in NAMES)}  {title[:90]}")

    # Common relevance set: median grade of the judges who saw the work; a two-judge tie takes the lower grade.
    common = {}
    for c, g in G.items():
        vals = sorted(g.values())
        common[c] = vals[(len(vals) - 1) // 2]
    cg = Counter(common.values())
    p(f"\nCommon relevance set over the union: grades 2/1/0 = {cg[2]}/{cg[1]}/{cg[0]}")

    # 3. Ranking stability
    p("\n## 3. Ranking stability\n")
    p("| Run | Top-20 works (O/C/Op) | Jaccard O-C | O-Op | C-Op | In all three top 20s | Positions identical in all three |")
    p("|---|---|---|---|---|---|---|")
    cseq = {n: {r: seq_to_clusters(data[n]["lists"][r], n, cid) for r in RUNS} for n in NAMES}
    for r in RUNS:
        tops = {n: {x for x in cseq[n][r][:20] if x} for n in NAMES}
        js = [jac(tops[a], tops[b]) for a, b in combinations(NAMES, 2)]
        inter = set.intersection(*tops.values())
        rawtop = {n: [cid[(n, w)] for w in data[n]["lists"][r][:20]] for n in NAMES}
        same = sum(1 for i in range(20) if len({tuple([rawtop[n][i] if i < len(rawtop[n]) else None]) for n in NAMES}) == 1)
        p(f"| {r} | {'/'.join(str(len(tops[n])) for n in NAMES)} | {js[0]:.2f} | {js[1]:.2f} | {js[2]:.2f} | {len(inter)} | {same}/20 |")
    for r in ("D1", "D2"):
        full = {n: {x for x in cseq[n][r] if x} for n in NAMES}
        js = [jac(full[a], full[b]) for a, b in combinations(NAMES, 2)]
        inter = set.intersection(*full.values())
        union = set.union(*full.values())
        p(f"{r} full lists: lengths {'/'.join(str(len(cseq[n][r])) for n in NAMES)}; "
          f"Jaccard O-C {js[0]:.2f}, O-Op {js[1]:.2f}, C-Op {js[2]:.2f}; in all three {len(inter)} of {len(union)} "
          f"({len(inter) / len(union):.2f})")

    # 4. Metrics as each experiment reported them (own pool, own judge)
    p("\n## 4. Metrics at rank 20, each against its own pool and judge (from metrics.csv)\n")
    p("| Run | P@20 O/C/Op | R@20 O/C/Op | nDCG@20 O/C/Op |")
    p("|---|---|---|---|")
    for r in RUNS:
        rows = [data[n]["metrics"][(r, 20)] for n in NAMES]
        p(f"| {r} | {' / '.join(f'{float(x['P']):.2f}' for x in rows)} | "
          f"{' / '.join(f'{float(x['R']):.2f}' for x in rows)} | {' / '.join(f'{float(x['nDCG']):.3f}' for x in rows)} |")

    # 5. Every list scored against the common relevance set
    p("\n## 5. All 27 lists scored against the common relevance set (exploratory)\n")
    out_rows = []
    p("| Run | k | P@k O/C/Op | mean | range | R@k O/C/Op | nDCG@k O/C/Op | grade-2 in top k O/C/Op |")
    p("|---|---|---|---|---|---|---|---|")
    for r in RUNS:
        ks = [10, 20] if r.startswith("B") else [10, 20, 30, 40, 50]
        for k in ks:
            ms = [score(cseq[n][r], common, k) for n in NAMES]
            Ps = [m["P"] for m in ms]
            for n, m in zip(NAMES, ms):
                out_rows.append({"replicate": n, "run": r, "label": LABEL[r], "list_length": len(cseq[n][r]), "k": k,
                                 "P": round(m["P"], 3), "R": round(m["R"], 3), "nDCG": round(m["nDCG"], 3),
                                 "P_len": round(m["P_len"], 3), "rel2": m["rel2"]})
            p(f"| {r} | {k} | {' / '.join(f'{x:.2f}' for x in Ps)} | {sum(Ps) / 3:.2f} | {max(Ps) - min(Ps):.2f} | "
              f"{' / '.join(f'{m['R']:.2f}' for m in ms)} | {' / '.join(f'{m['nDCG']:.3f}' for m in ms)} | "
              f"{' / '.join(str(m['rel2']) for m in ms)} |")
        if r.startswith("D"):
            ms = [score(cseq[n][r], common, len(cseq[n][r])) for n in NAMES]
            p(f"| {r} | full | {' / '.join(f'{m['P']:.2f}' for m in ms)} | | | {' / '.join(f'{m['R']:.2f}' for m in ms)} | "
              f"{' / '.join(f'{m['nDCG']:.3f}' for m in ms)} | {' / '.join(str(m['rel2']) for m in ms)} |")
    (HERE / "analysis").mkdir(exist_ok=True)
    with open(HERE / "analysis" / "common_qrels_metrics.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(out_rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(out_rows)

    # 5b. D1 minus D2 within each replicate
    p("\nD1 minus D2 at k = 20 under the common relevance set:")
    for n in NAMES:
        a, b = score(cseq[n]["D1"], common, 20), score(cseq[n]["D2"], common, 20)
        p(f"  {n}: P {a['P'] - b['P']:+.2f}, nDCG {a['nDCG'] - b['nDCG']:+.3f}")
    p("D1 minus D2 at k = 20, own pool and judge:")
    for n in NAMES:
        a, b = data[n]["metrics"][("D1", 20)], data[n]["metrics"][("D2", 20)]
        p(f"  {n}: P {float(a['P']) - float(b['P']):+.2f}, nDCG {float(a['nDCG']) - float(b['nDCG']):+.3f}")

    # 6. Basic versus deep, per replicate, under the common relevance set
    p("\n## 6. Basic versus deep research (common relevance set)\n")
    rel = {c for c, g in common.items() if g == 2}
    for n in NAMES:
        basic = set().union(*({x for x in cseq[n][r][:20] if x} for r in RUNS[:7])) & rel
        deep = set().union(*({x for x in cseq[n][r] if x} for r in ("D1", "D2"))) & rel
        p(f"{n}: basic union {len(basic)}, deep union {len(deep)}, deep only {len(deep - basic)}, basic only {len(basic - deep)}")
    alldeep = {r: set().union(*({x for x in cseq[n][r] if x} for n in NAMES)) & rel for r in ("D1", "D2")}
    p(f"Grade-2 works found by D1 in any replicate: {len(alldeep['D1'])}; by D2 in any replicate: {len(alldeep['D2'])}; "
      f"by either: {len(alldeep['D1'] | alldeep['D2'])} of {len(rel)}")
    for r in ("D1", "D2"):
        per = [{x for x in cseq[n][r] if x} & rel for n in NAMES]
        p(f"{r}: grade-2 works in every replicate's list {len(set.intersection(*per))}, in at least one {len(set.union(*per))}")
    never = rel - set().union(*({x for x in cseq[n][r] if x} for n in NAMES for r in ("D1", "D2")))
    p(f"Grade-2 works no deep run found in any replicate: {len(never)}")
    for c in sorted(never):
        n0, w0 = next(iter(clusters[c].items()))
        p(f"  {c} {data[n0]['works'][w0]['title'][:90]}")

    # 7. Basic-run order within each service, per replicate
    p("\n## 7. Order of the basic query types (strict P@20 and nDCG@20, own judge)\n")
    for n in NAMES:
        m = data[n]["metrics"]
        p(f"{n}: " + "; ".join(f"{r} {float(m[(r, 20)]['P']):.2f}/{float(m[(r, 20)]['nDCG']):.3f}" for r in RUNS[:7]))


if __name__ == "__main__":
    main()
