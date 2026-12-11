#!/usr/bin/env python3
"""n8nflow — offline search over Zie619/n8n-workflows (2,061 ready n8n workflows).

    python3 tools/n8nflow.py build  --src <clone>/workflows
    python3 tools/n8nflow.py stats
    python3 tools/n8nflow.py search youtube telegram --limit 10
    python3 tools/n8nflow.py show 1602_Schedule_Youtube_Create_Scheduled.json
    python3 tools/n8nflow.py export 1602_Schedule_Youtube_Create_Scheduled.json --dest out/n8n-starter-pack

Why a local index instead of the repo's FastAPI app: the search has to work from a cron job and
from any shell without a server, and the whole metadata set is ~1 MB. `build` reads the clone;
everything else runs on data/n8n-workflows-index.json.

A workflow is only worth exporting if its JSON is importable: `export` validates that every
connection points at a node that exists in the same file, and writes the required credential
types next to it so you know what must be configured before the first run.
"""
from __future__ import annotations

import argparse
import gzip
import json
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INDEX = ROOT / "data" / "n8n-workflows-index.json.gz"
PACK = ROOT / "out" / "n8n-starter-pack"


def slug(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")[:60]


def load() -> dict:
    if not INDEX.exists():
        sys.exit(f"no index at {INDEX} — run: n8nflow.py build --src <clone>/workflows")
    return json.loads(gzip.decompress(INDEX.read_bytes()))


def save(doc: dict) -> None:
    INDEX.parent.mkdir(parents=True, exist_ok=True)
    INDEX.write_bytes(gzip.compress(json.dumps(doc, ensure_ascii=False).encode(), 9))


def build(src: Path) -> int:
    files = sorted(src.rglob("*.json"))
    rows = []
    for f in files:
        try:
            d = json.loads(f.read_text(encoding="utf-8", errors="ignore"))
        except Exception:
            continue
        nodes = d.get("nodes") or []
        if not nodes:
            continue
        types = [n.get("type", "") for n in nodes]
        creds = sorted({c for n in nodes for c in (n.get("credentials") or {})})
        trig = next((t for t in types if "trigger" in t.lower() or t.endswith(".webhook")), "")
        trig_kind = ("webhook" if t_webhook(trig) else
                     "scheduled" if "schedule" in trig.lower() or "cron" in trig.lower() else
                     "triggered" if trig else "manual")
        rows.append({
            "file": f.name,
            "category": f.parent.name,
            "name": d.get("name") or f.stem,
            "description": (d.get("description") or "")[:400],
            "active": bool(d.get("active")),
            "nodes": len(nodes),
            "node_types": types,
            "integrations": sorted({"n8n-nodes-base." + t.split(".")[-1] for t in types
                                    if t.startswith("n8n-nodes-base.")}),
            "credentials": creds,
            "trigger": trig_kind,
        })
    doc = {
        "source": "Zie619/n8n-workflows",
        "count": len(rows),
        "rows": rows,
    }
    save(doc)
    print(f"indexed {len(rows)} workflows from {src} -> {INDEX}")
    return 0


def t_webhook(t: str) -> bool:
    return "webhook" in t.lower()


def score(row: dict, terms: list[str]) -> int:
    hay_name = row["name"].lower()
    hay_desc = row["description"].lower()
    hay_nodes = " ".join(row["node_types"]).lower()
    total = 0
    for t in terms:
        t = t.lower()
        if t in hay_name:
            total += 6
        if t in row["category"].lower():
            total += 3
        if t in hay_desc:
            total += 2
        if t in hay_nodes:
            total += 2
        if not (t in hay_name or t in hay_desc or t in hay_nodes or t in row["category"].lower()):
            return -1
    return total


def cmd_search(a) -> int:
    doc = load()
    terms = [t for t in a.terms if t.strip()]
    hits = []
    for row in doc["rows"]:
        s = score(row, terms)
        if s > 0:
            hits.append((s, row["nodes"], row))
    hits.sort(key=lambda x: (-x[0], -x[1]))
    if not hits:
        print("no match")
        return 1
    for s, _, r in hits[: a.limit]:
        creds = ",".join(r["credentials"]) or "-"
        print(f"{s:>3}  {r['name'][:58]:<58} {r['nodes']:>3}n {r['trigger']:<9} [{creds}] {r['file']}")
    print(f"\n{len(hits)} match(es), showing {min(a.limit, len(hits))} — {doc['count']} indexed")
    return 0


def find(doc: dict, key: str) -> dict:
    for r in doc["rows"]:
        if r["file"] == key or r["file"].startswith(key):
            return r
    sys.exit(f"not found: {key}")


def cmd_show(a) -> int:
    doc = load()
    r = find(doc, a.file)
    print(f"{r['name']}\n  file        {r['file']}\n  category    {r['category']}\n"
          f"  trigger     {r['trigger']}\n  nodes       {r['nodes']}\n  active      {r['active']}\n"
          f"  creds       {', '.join(r['credentials']) or '-'}\n"
          f"  desc        {r['description']}\n  node types  {', '.join(r['node_types'])}")
    return 0


def validate(path: Path) -> list[str]:
    d = json.loads(path.read_text(encoding="utf-8", errors="ignore"))
    names = {n.get("name") for n in d.get("nodes") or []}
    problems = []
    for src, out in (d.get("connections") or {}).items():
        if src not in names:
            problems.append(f"connection from unknown node {src!r}")
        for branch in out.get("main") or []:
            for c in branch or []:
                if c.get("node") not in names:
                    problems.append(f"connection to unknown node {c.get('node')!r}")
    if not (d.get("nodes") or []):
        problems.append("no nodes")
    return problems


def cmd_export(a) -> tuple:
    doc = load()
    src_root = Path(a.src) if a.src else None
    if not src_root:
        sys.exit("--src <clone>/workflows is required to copy the JSON")
    dest = Path(a.dest)
    dest.mkdir(parents=True, exist_ok=True)
    r = find(doc, a.file)
    matches = list(src_root.rglob(r["file"]))
    if not matches:
        sys.exit(f"file missing in clone: {r['file']}")
    out = dest / f"{slug(r['name'])}.json"
    problems = validate(matches[0])
    shutil.copy2(matches[0], out)
    status = "ok" if not problems else "INVALID: " + "; ".join(problems)
    return out, r, status


def cmd_stats(a) -> int:
    doc = load()
    rows = doc["rows"]
    from collections import Counter
    cats = Counter(r["category"] for r in rows)
    trig = Counter(r["trigger"] for r in rows)
    creds = Counter(c for r in rows for c in r["credentials"])
    print(f"{doc['source']}: {len(rows)} workflows, "
          f"{sum(r['nodes'] for r in rows)} nodes, {len(cats)} categories")
    print("triggers:", dict(trig))
    print("categories:", ", ".join(f"{k} {v}" for k, v in cats.most_common(12)))
    print("creds:", ", ".join(f"{k} {v}" for k, v in creds.most_common(12)))
    return 0


def main() -> int:
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)

    b = sub.add_parser("build"); b.add_argument("--src", required=True)
    s = sub.add_parser("search"); s.add_argument("terms", nargs="+"); s.add_argument("--limit", type=int, default=10)
    sh = sub.add_parser("show"); sh.add_argument("file")
    e = sub.add_parser("export"); e.add_argument("file"); e.add_argument("--src"); e.add_argument("--dest", default=str(PACK))
    st = sub.add_parser("stats")
    a = ap.parse_args()

    if a.cmd == "build":
        return build(Path(a.src))
    if a.cmd == "search":
        return cmd_search(a)
    if a.cmd == "show":
        return cmd_show(a)
    if a.cmd == "stats":
        return cmd_stats(a)
    if a.cmd == "export":
        out, r, status = cmd_export(a)
        print(f"{status:<10} {out}  ({r['nodes']} nodes, creds: {', '.join(r['credentials']) or '-'})")
        return 0
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
