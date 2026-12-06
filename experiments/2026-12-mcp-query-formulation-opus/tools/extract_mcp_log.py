"""Extract every MCP tool call and its verbatim response from a Claude Code
session transcript, for the experiment's audit trail.

Usage:
    python extract_mcp_log.py TRANSCRIPT.jsonl OUT_DIR --since 2026-12-04T12:05:25Z --until 2026-12-04T12:15:00Z

--since and --until (UTC, ISO 8601) bound the experiment, so later calls in the same
session (for example, citation checks while writing) are not added to the log.

Writes OUT_DIR/raw/NNN_<tool>.json (call arguments plus verbatim response text)
and OUT_DIR/LOG.md (one row per call). Responses that the host saved to disk
because they were large are read back from that file, so every response is
stored in full.
"""
import argparse
import json
import re
from pathlib import Path

PREFIXES = ("mcp__Scite__", "mcp__Consensus__", "mcp__Undermind__", "mcp__OpenAlex__")
# In the Opus replication session the connectors are exposed under server IDs, not names.
# Map each ID to its service name so raw files and the log keep the original naming.
SERVER_ALIASES = {
    "304fa44b-d94f-4c9d-8a46-2d3012671997": "Scite",
    "97182767-7e0a-4535-82fc-c3dc200f61cf": "Consensus",
    "a01efec8-16d8-4590-89f8-4bc8830f2fd4": "Undermind",
    "e0657873-a913-4947-aa4f-1ced70db5418": "OpenAlex",
}
PREFIXES = PREFIXES + tuple(f"mcp__{k}__" for k in SERVER_ALIASES)
EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
# Institutional proxy prefixes (e.g. http://libproxy.example.edu/login?url=) are stripped,
# leaving the target link, so the public log does not identify the connected account's institution.
PROXY = re.compile(r"https?://libproxy\.[A-Za-z0-9.-]+/login\?url=")
# Institutional link-resolver (OpenURL) links are replaced with a placeholder for the same reason.
RESOLVER = re.compile(r"https?://[A-Za-z0-9.-]+/openurl/[^\s\"')\]>]+")
RESOLVER_NOTE = "[institutional link resolver URL removed]"
# Opus replication: LibKey links carry the institution's library number, so they are replaced too.
LIBKEY = re.compile(r"https?://libkey\.io/libraries/\d+/[^\s\"')\]>]+")
LIBKEY_NOTE = "[institutional LibKey URL removed]"
PERSISTED = re.compile(r"(?:Full output saved to:|Output has been saved to) (\S+?\.(?:json|txt))")


def result_text(content):
    if isinstance(content, str):
        return content
    parts = []
    for block in content or []:
        if isinstance(block, dict) and block.get("type") == "text":
            parts.append(block.get("text", ""))
    return "\n".join(parts)


def unpersist(text):
    m = PERSISTED.search(text)
    if not m:
        return text, None
    path = Path(m.group(1))
    raw = path.read_text(encoding="utf-8")
    try:
        data = json.loads(raw)
    except json.JSONDecodeError:
        return raw, str(path)
    if isinstance(data, list):
        return result_text(data), str(path)
    return json.dumps(data, ensure_ascii=False), str(path)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("transcript")
    ap.add_argument("out_dir")
    ap.add_argument("--since", default="")
    ap.add_argument("--until", default="")
    args = ap.parse_args()

    calls, results = [], {}
    for line in open(args.transcript, encoding="utf-8"):
        rec = json.loads(line)
        content = rec.get("message", {}).get("content")
        if not isinstance(content, list):
            continue
        for block in content:
            if not isinstance(block, dict):
                continue
            if block.get("type") == "tool_use" and block.get("name", "").startswith(PREFIXES):
                ts = rec.get("timestamp", "")
                if ts >= args.since and (not args.until or ts < args.until):
                    calls.append((rec.get("timestamp"), block))
            elif block.get("type") == "tool_result":
                results[block.get("tool_use_id")] = (rec.get("timestamp"), block)

    out = Path(args.out_dir)
    (out / "raw").mkdir(parents=True, exist_ok=True)
    rows = []
    for i, (ts, block) in enumerate(calls, 1):
        res_ts, res = results.get(block["id"], (None, {}))
        text, source = unpersist(result_text(res.get("content")))
        text, n_redacted = EMAIL.subn("[email redacted]", text)
        text, n_proxy = PROXY.subn("", text)
        text, n_resolver = RESOLVER.subn(RESOLVER_NOTE, text)
        text, n_libkey = LIBKEY.subn(LIBKEY_NOTE, text)
        tool = block["name"].split("__", 2)[-1]
        server = block["name"].split("__")[1]
        server = SERVER_ALIASES.get(server, server)
        name = f"{i:03d}_{server}_{tool}.json"
        record = {
            "seq": i,
            "tool_use_id": block["id"],
            "tool": block["name"],
            "called_at": ts,
            "returned_at": res_ts,
            "is_error": bool(res.get("is_error")),
            "arguments": block.get("input"),
            "response_text": text,
            "response_restored_from": source,
            "redactions": "; ".join(x for x in (
                f"{n_redacted} email address(es) replaced with [email redacted]" if n_redacted else "",
                f"{n_proxy} institutional proxy prefix(es) removed from links" if n_proxy else "",
                f"{n_resolver} link resolver URL(s) replaced with {RESOLVER_NOTE}" if n_resolver else "",
                f"{n_libkey} LibKey URL(s) replaced with {LIBKEY_NOTE}" if n_libkey else "") if x) or None,
        }
        (out / "raw" / name).write_text(json.dumps(record, ensure_ascii=False, indent=2), encoding="utf-8")
        summary = json.dumps(block.get("input"), ensure_ascii=False)
        if len(summary) > 160:
            summary = summary[:157] + "..."
        rows.append(f"| {i} | {ts} | {server} `{tool}` | `{summary.replace('|', '/')}` | {len(text):,} chars | [raw](raw/{name}) |")

    log = ["# Call log", "",
           "Generated by `tools/extract_mcp_log.py` from the session transcript. Every MCP call made",
           "after the protocol was committed is listed, in order, with a link to its verbatim response.", "",
           "| # | Called at (UTC) | Tool | Arguments (truncated) | Response size | Raw |",
           "|---|---|---|---|---|---|"] + rows
    (out / "LOG.md").write_text("\n".join(log) + "\n", encoding="utf-8")
    print(f"{len(rows)} calls written")


if __name__ == "__main__":
    main()
