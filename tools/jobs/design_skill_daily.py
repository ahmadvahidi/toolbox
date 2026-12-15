#!/usr/bin/env python3
"""Daily, verifiable exercise of the three installed frontend-design skills.

Subcommands are also registered as individual jobs in toolbox_daily_use.py.
Every run leaves real tool output under toolbox-repo/out/ and prints one JSON
evidence line with the artifact path.
"""
import argparse
import collections
import datetime as dt
import json
import os
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]
UI_SEARCH = Path("/opt/data/skills/creative/ui-ux-pro-max/scripts/search.py")
TASTE = Path("/opt/data/skills/creative/design-taste-frontend")
IMPECCABLE = Path("/opt/data/skills/impeccable/scripts/impeccable")
CHROME = Path("/opt/data/home/.cache/ms-playwright/chromium_headless_shell-1255/chrome-headless-shell-linux64/chrome-headless-shell")

UI_QUERIES = [
    "AI developer tool dark minimal",
    "fintech analytics dashboard accessible",
    "SaaS operations console dense data",
    "creative portfolio editorial bold",
    "health appointment booking calm",
    "ecommerce checkout trustworthy minimal",
]
TRADES = ["developer tool", "AI platform", "fintech", "analytics product", "security software", "API platform"]
SCAN_TARGETS = [
    "/opt/data/workspace/video-library/web",
    "/opt/data/workspace/permanent-record-fa/html",
    "/opt/data/workspace/opengym/guide-ahmad-fa.html",
    "/opt/data/workspace/deutsch-treffs/guide.html",
    "/opt/data/workspace/prompt-builder/index.html",
    "/opt/data/workspace/forward-observer/forward-observer.html",
    "/opt/data/workspace/turret-demo/index.html",
    "/opt/data/workspace/replica-demo/clone.html",
]


def run(cmd, cwd, env=None, timeout=240):
    return subprocess.run([str(c) for c in cmd], cwd=str(cwd), env=env,
                          capture_output=True, text=True, timeout=timeout)


def write_json(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def uiux(out):
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    query = UI_QUERIES[dt.date.today().toordinal() % len(UI_QUERIES)]
    project = "Daily " + query.title()
    r = run([sys.executable, UI_SEARCH, query, "--design-system", "--preview",
             "-p", project, "--output-dir", out], cwd=out)
    (out / "design-system.txt").write_text(r.stdout + r.stderr, encoding="utf-8")
    preview = out / "preview.html"
    if r.returncode != 0 or not preview.is_file() or preview.stat().st_size < 1000:
        raise RuntimeError(f"ui-ux-pro-max failed rc={r.returncode}: {(r.stderr or r.stdout)[-400:]}")
    evidence = {
        "tool": "ui-ux-pro-max-skill",
        "query": query,
        "out": str(preview),
        "preview_bytes": preview.stat().st_size,
        "design_system_bytes": (out / "design-system.txt").stat().st_size,
    }
    write_json(out / "evidence.json", evidence)
    return evidence


def taste(out):
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    trade = TRADES[dt.date.today().toordinal() % len(TRADES)]
    env = dict(os.environ, CHROME_PATH=str(CHROME))
    start = run(["node", TASTE / "scripts/start.mjs", "deal", "--page", "software",
                 "--trade", trade, "--history", ".taste-skill/history.json"],
                cwd=out, env=env)
    layout = run(["node", TASTE / "assets/layout/deal.mjs", "--type", "software",
                  "--has", "ui", "--history", ".taste-skill/layout-history.json"],
                 cwd=out, env=env)
    (out / "start.txt").write_text(start.stdout + start.stderr, encoding="utf-8")
    (out / "layout.txt").write_text(layout.stdout + layout.stderr, encoding="utf-8")
    if start.returncode != 0 or layout.returncode != 0:
        raise RuntimeError(f"taste-skill failed start={start.returncode} layout={layout.returncode}: "
                           f"{(start.stderr or layout.stderr)[-400:]}")
    palette = next((line.split()[0] for line in start.stdout.splitlines()
                    if line.startswith("  ") and line.split() and not line.startswith("   ")), "unknown")
    hero = next((line.split(":", 1)[1].split()[0] for line in layout.stdout.splitlines()
                 if line.startswith("hero:")), "unknown")
    plan = {
        "date": dt.date.today().isoformat(),
        "trade": trade,
        "palette": palette,
        "hero": hero,
        "start_output": str(out / "start.txt"),
        "layout_output": str(out / "layout.txt"),
    }
    write_json(out / "design-plan.json", plan)
    return {"tool": "taste-skill", "trade": trade, "palette": palette, "hero": hero,
            "out": str(out / "design-plan.json"),
            "start_bytes": (out / "start.txt").stat().st_size,
            "layout_bytes": (out / "layout.txt").stat().st_size}


def impeccable(out_file):
    out_file = Path(out_file)
    out_file.parent.mkdir(parents=True, exist_ok=True)
    work = out_file.parent / f"impeccable-work-{dt.date.today().isoformat()}"
    work.mkdir(parents=True, exist_ok=True)
    target = SCAN_TARGETS[dt.date.today().toordinal() % len(SCAN_TARGETS)]
    if not Path(target).exists():
        raise RuntimeError(f"scan target missing: {target}")
    env = dict(os.environ, IMPECCABLE_NO_UPDATE_CHECK="1", IMPECCABLE_OFFLINE="1")
    r = run([IMPECCABLE, "detect", "--json", target], cwd=work, env=env, timeout=300)
    if r.returncode not in (0, 2):
        raise RuntimeError(f"impeccable failed rc={r.returncode}: {r.stderr[-400:]}")
    try:
        findings = json.loads(r.stdout)
    except json.JSONDecodeError as exc:
        raise RuntimeError(f"impeccable returned invalid JSON: {exc}; {r.stdout[:200]}") from exc
    if not isinstance(findings, list):
        raise RuntimeError("impeccable JSON is not a findings list")
    write_json(out_file, findings)
    rules = collections.Counter(f.get("antipattern", "unknown") for f in findings)
    severities = collections.Counter(f.get("severity", "unknown") for f in findings)
    evidence = {
        "tool": "impeccable",
        "target": target,
        "out": str(out_file),
        "findings": len(findings),
        "top_rules": rules.most_common(5),
        "severities": dict(severities),
    }
    write_json(out_file.with_suffix(".evidence.json"), evidence)
    return evidence


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="mode", required=True)
    for name in ("uiux", "taste", "impeccable"):
        p = sub.add_parser(name)
        p.add_argument("--out", required=True)
    p = sub.add_parser("all")
    p.add_argument("--out-root", required=True)
    args = ap.parse_args()

    if args.mode == "uiux":
        result = uiux(args.out)
    elif args.mode == "taste":
        result = taste(args.out)
    elif args.mode == "impeccable":
        result = impeccable(args.out)
    else:
        root = Path(args.out_root)
        root.mkdir(parents=True, exist_ok=True)
        date = dt.date.today().isoformat()
        results = [
            uiux(root / f"ui-ux-pro-max-{date}"),
            taste(root / f"taste-skill-{date}"),
            impeccable(root / f"impeccable-{date}.json"),
        ]
        write_json(root / "summary.json", results)
        for item in results:
            print(f"{item['tool']}: ok -> {item['out']}")
        return 0
    print(json.dumps(result, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())