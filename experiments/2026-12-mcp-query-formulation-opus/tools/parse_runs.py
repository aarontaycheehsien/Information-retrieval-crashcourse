"""Parse the verbatim tool responses in raw/ into one ranked list per run (runs/*.json).

Each run file records which raw response(s) it was parsed from, so every rank can be
traced back to the vendor's own output.
"""
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
RAW = HERE / "raw"
RUNS = HERE / "runs"

# Basic runs: run id -> (service, tool, query type, raw file)
BASIC = {
    "B1": ("Scite", "search_literature", "Boolean", "006_Scite_search_literature.json"),
    "B2": ("Scite", "search_literature", "Keywords", "007_Scite_search_literature.json"),
    "B3": ("Scite", "search_literature", "Natural-language question", "008_Scite_search_literature.json"),
    "B4": ("Consensus", "search", "Boolean", "009_Consensus_search.json"),
    "B5": ("Consensus", "search", "Keywords", "010_Consensus_search.json"),
    "B6": ("Consensus", "search", "Natural-language question", "011_Consensus_search.json"),
    "B7": ("Undermind", "search_papers", "Hypothetical abstract", "012_Undermind_search_papers.json"),
}
UNDERMIND_DOIS = ["013_Undermind_get_paper_info.json"]


def norm_doi(doi):
    if not doi:
        return None
    doi = doi.strip().rstrip(").,").lower()
    return re.sub(r"^https?://(dx\.)?doi\.org/", "", doi)


def clean(text):
    return re.sub(r"\s+", " ", text or "").strip()


def load(name):
    text = json.loads((RAW / name).read_text(encoding="utf-8"))["response_text"]
    if text.startswith('{"result"'):
        text = json.loads(text)["result"]  # Undermind wraps its text in {"result": ...}
    return text


def parse_scite(text):
    data = json.loads(text)
    return [{"rank": i, "title": clean(h.get("title")), "doi": norm_doi(h.get("doi")),
             "year": h.get("year"), "vendor_id": h.get("doi"), "abstract": clean(h.get("abstract"))}
            for i, h in enumerate(data["hits"], 1)]


CONS_HEAD = re.compile(r"^\[(\d+)\] \[(.+?)\]\((.+?)\) \((.*)\)$", re.M)


def parse_consensus_search(text):
    heads = list(CONS_HEAD.finditer(text))
    items = []
    for j, m in enumerate(heads):
        end = heads[j + 1].start() if j + 1 < len(heads) else len(text)
        block = text[m.end():end]
        lines = [ln for ln in block.splitlines()
                 if not re.match(r"\s*(id:|Study:|Institutions:|Access through|Full-text excerpts|>)", ln)]
        meta = m.group(4)
        doi = re.search(r"DOI: (\S+?)\)?$", meta)
        year = re.search(r"\b(19|20)\d{2}\b", meta)
        vid = re.search(r"id: (\S+)", block)
        items.append({"rank": int(m.group(1)), "title": clean(m.group(2)),
                      "doi": norm_doi(doi.group(1)) if doi else None,
                      "year": int(year.group(0)) if year else None,
                      "vendor_id": vid.group(1) if vid else m.group(3),
                      "abstract": clean(" ".join(lines))[:4000]})
    return items


UM_ENTRY = re.compile(r"^\[(\w+)\] (.+?) \((\d{4})\)\n", re.M | re.S)


def undermind_dois():
    dois = {}
    for name in UNDERMIND_DOIS:
        text = load(name)
        for m in re.finditer(r"\[(\w+)\] .*? - (?:DOI: (\S+)|Link: (\S+))", text, re.S):
            dois[m.group(1)] = norm_doi(m.group(2)) if m.group(2) else None
    return dois


def parse_undermind_search(text, dois):
    heads = list(UM_ENTRY.finditer(text))
    items = []
    for j, m in enumerate(heads):
        end = heads[j + 1].start() if j + 1 < len(heads) else len(text)
        body = text[m.end():end].split("\nPDF symbols")[0]
        abstract = body.split("\n\n", 1)[1] if "\n\n" in body else ""
        items.append({"rank": j + 1, "title": clean(m.group(2)), "doi": dois.get(m.group(1)),
                      "year": int(m.group(3)), "vendor_id": m.group(1), "abstract": clean(abstract)})
    return items


D1_LIST = "018_Undermind_inspect_deep_searches.json"
D1_INFO = "019_Undermind_get_paper_info.json"


def undermind_info(name):
    """cite key -> {doi, title, year, abstract} from a get_paper_info (full) response."""
    text = load(name)
    heads = list(re.finditer(r"^\[(\w+)\] (.+?) \((\d{4}|Unknown Year)\)\n", text, re.M | re.S))
    info = {}
    for j, m in enumerate(heads):
        end = heads[j + 1].start() if j + 1 < len(heads) else len(text)
        body = text[m.end():end].split("\nPDF symbols")[0]
        doi = re.search(r"^DOI: (\S+)", body, re.M)
        abstract = body.split("\n\n", 1)[1] if "\n\n" in body else ""
        info[m.group(1)] = {"doi": norm_doi(doi.group(1)) if doi else None, "title": clean(m.group(2)),
                            "year": int(m.group(3)) if m.group(3).isdigit() else None,
                            "abstract": clean(abstract)}
    return info


def parse_d1():
    text = load(D1_LIST)
    info = undermind_info(D1_INFO)
    native = re.findall(r"^\s+\[(\w+)\] r=([\d.]+) - ", text, re.M)
    items = []
    for rank, (key, score) in enumerate(native, 1):
        rec = info[key]
        items.append({"rank": rank, "title": rec["title"], "doi": rec["doi"], "year": rec["year"],
                      "vendor_id": key, "vendor_score": float(score), "abstract": rec["abstract"]})
    summary_list = re.findall(r"^\s+\d+\. \[(\w+)\] \*", text, re.M)
    return items, summary_list


D2_THREAD = "022_Consensus_get_thread.json"


def parse_d2():
    d = json.loads(load(D2_THREAD))
    it = d["interactions"][0]
    resp = it["response"]
    section = resp[resp.index("## Ranked Papers"):]
    section = section[:section.index("\n## ", 5)] if "\n## " in section[5:] else section
    rows = re.findall(r"^\| (\d+) \| (.+?) \| .*\| ([^|]*?) \|\s*$", section, re.M)
    cites = {norm_doi(c.get("doi")): c for c in it["citations"] if c.get("doi")}
    by_title = {re.sub(r"[^a-z0-9]", "", c["title"].lower()): c for c in it["citations"]}
    items = []
    for rank, title, doi in rows:
        doi = norm_doi(doi) if doi.strip().lower().startswith("10.") else None  # e.g. "doi not available"
        c = cites.get(doi) or by_title.get(re.sub(r"[^a-z0-9]", "", title.lower()))
        items.append({"rank": int(rank), "title": clean(title), "doi": doi or (norm_doi(c.get("doi")) if c else None),
                      "year": c.get("year") if c else None, "vendor_id": c.get("paper_id") if c else None,
                      "abstract": ""})
    meta = {"stats": it["stats"], "step_count": it["step_count"], "n_cited": len(it["citations"]),
            "status": it["status"], "mode": it["mode"]}
    return items, meta


def main():
    RUNS.mkdir(exist_ok=True)
    items2, meta2 = parse_d2()
    out = {"run_id": "D2", "service": "Consensus", "tool": "create_thread (deep)", "query_type": "Research brief",
           "parsed_from": [f"raw/{D2_THREAD}"],
           "ranking_used": "the explicit 'Ranked Papers' table in the Consensus report (protocol section 5)",
           "consensus_reported": meta2, "n_items": len(items2), "items": items2}
    (RUNS / "D2.json").write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    print("D2 Consensus deep", len(items2), "items,", sum(1 for i in items2 if not i["doi"]), "without DOI;", meta2)
    items, summary_list = parse_d1()
    out = {"run_id": "D1", "service": "Undermind", "tool": "launch_deep_search", "query_type": "Research brief",
           "parsed_from": [f"raw/{D1_LIST}", f"raw/{D1_INFO}"],
           "ranking_used": "native relevant-paper list, ordered by Undermind's relevance score r (protocol section 5)",
           "summary_ranked_list_not_scored": summary_list,
           "n_items": len(items), "items": items}
    (RUNS / "D1.json").write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    print("D1 Undermind deep", len(items), "items,", sum(1 for i in items if not i["doi"]), "without DOI;",
          "summary list", len(summary_list))
    um = undermind_dois()
    for run, (service, tool, qtype, raw) in BASIC.items():
        text = load(raw)
        if service == "Scite":
            items = parse_scite(text)
        elif service == "Consensus":
            items = parse_consensus_search(text)
        else:
            items = parse_undermind_search(text, um)
        out = {"run_id": run, "service": service, "tool": tool, "query_type": qtype,
               "parsed_from": [f"raw/{raw}"] + ([f"raw/{n}" for n in UNDERMIND_DOIS] if service == "Undermind" else []),
               "n_items": len(items), "items": items}
        (RUNS / f"{run}.json").write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
        missing = sum(1 for i in items if not i["doi"])
        print(run, service, qtype, len(items), "items,", missing, "without DOI")


if __name__ == "__main__":
    main()
