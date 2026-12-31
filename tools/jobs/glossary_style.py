#!/usr/bin/env python3
"""Daily job: 9 styles from alirezach/glossary-of-design -> a contact sheet for a prompt kit.

    python3 tools/jobs/glossary_style.py --out out/glossary-{date}.html

Reads the local clone at /opt/data/workspace/glossary-of-design (data/styles.json + images),
picks a rotating shortlist of styles that fit our how-it-works videos (technical drawing,
isometric, Persian pattern, photography, camera movement), and writes one HTML sheet with
each style's Persian name, English keyword and sample image. Prints the numbers for the index.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
GLOSSARY = Path("/opt/data/workspace/glossary-of-design")
IDS = [
    "blueprint-technical-drawing",
    "technical-patent-drawing",
    "isometric-flat",
    "isometric-pixel-illustration",
    "haft-rang-tilework",
    "moarraq-tile-mosaic",
    "ilkhanid-tabriz-miniature",
    "macro-photography",
    "dolly-zoom",
]
HTML = """<!doctype html><meta charset="utf-8"><title>Glossary of Design — style kit</title>
<style>
body{background:#0d1117;color:#e6edf3;font:15px/1.45 system-ui,sans-serif;margin:0;padding:28px}
h1{font-size:22px;margin:0 0 4px}p.sub{color:#8b949e;margin:0 0 22px}
.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}
.card{background:#161b22;border:1px solid #30363d;border-radius:10px;overflow:hidden}
.card img{width:100%;aspect-ratio:16/10;object-fit:cover;display:block}
.meta{padding:12px 14px}.fa{font-weight:600;direction:rtl;text-align:right;font-size:16px}
.en{color:#8b949e;font-size:13px;margin-top:2px}
.kw{margin-top:8px;font-family:ui-monospace,monospace;font-size:12.5px;color:#7ee787;background:#0d1117;padding:5px 7px;border-radius:6px}
</style>
<h1>Glossary of Design — style kit</h1>
<p class="sub">{n} of {total} styles · alirezach/glossary-of-design (CC BY-SA 4.0) · {date}</p>
<div class="grid">{cards}</div>
"""


def card(style: dict, base: str) -> str:
    return (
        f'<div class="card"><img src="{base}/{style["image"]}">'
        f'<div class="meta"><div class="fa">{style["name_fa"]}</div>'
        f'<div class="en">{style.get("name_en", "")}</div>'
        f'<div class="kw">{style["keyword"]}</div></div></div>'
    )


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=str(ROOT / "out" / "glossary-{date}.html"))
    a = ap.parse_args()
    today = dt.date.today()
    out = Path(a.out.replace("{date}", today.isoformat()))
    styles = json.loads((GLOSSARY / "data" / "styles.json").read_text(encoding="utf-8"))
    by_id = {s["id"]: s for s in styles}
    chosen = [by_id[i] for i in IDS if i in by_id]
    # rotate the 9-card order by date so the sheet differs each day
    k = today.toordinal() % max(1, len(chosen))
    chosen = chosen[k:] + chosen[:k]
    cards = "".join(card(s, GLOSSARY.as_uri()) for s in chosen)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text((HTML.replace("{n}", str(len(chosen))).replace("{total}", str(len(styles)))
         .replace("{date}", today.isoformat()).replace("{cards}", cards)), encoding="utf-8")
    print(json.dumps({
        "date": today.isoformat(),
        "styles_total": len(styles),
        "cards": len(chosen),
        "with_prompt": sum(1 for s in chosen if s.get("prompt")),
        "keywords": [s["keyword"] for s in chosen],
        "out": str(out),
        "bytes": out.stat().st_size,
    }, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
