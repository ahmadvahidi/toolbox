#!/usr/bin/env python3
"""design_md — turn a DESIGN.md token file into a real page (CSS vars + demo HTML).

    python3 tools/design_md.py <DESIGN.md> --out out/page.html [--title "..."]

Reads the YAML front block of a VoltAgent/awesome-design-md file, emits CSS custom
properties for every colour / type step / radius / space, then a small demo page
(hero, three panels, primary button) built only from those tokens, so a design
system can be reviewed as pixels instead of a spec.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import yaml

def css_vars(spec: dict) -> str:
    out = []
    for name, value in (spec.get("colors") or {}).items():
        out.append(f"  --c-{name}: {value};")
    for name, step in (spec.get("typography") or {}).items():
        if not isinstance(step, dict):
            continue
        s = name.replace("_", "-")
        out += [f"  --t-{s}-{k}: {step.get(v)};" for k, v in
                (("size", "fontSize"), ("weight", "fontWeight"), ("lh", "lineHeight"),
                 ("ls", "letterSpacing"), ("family", "fontFamily"))]
    for name, value in (spec.get("rounded") or {}).items():
        out.append(f"  --r-{name}: {value};")
    for name, value in (spec.get("spacing") or {}).items():
        out.append(f"  --s-{name}: {value};")
    return "\n".join(out)

def page(spec: dict, title: str) -> str:
    colors = list((spec.get("colors") or {}).items())
    swatches = "\n".join(
        f'      <div class="sw"><span style="background:{v}"></span><b>{n}</b><code>{v}</code></div>'
        for n, v in colors)
    tsteps = [(n, s) for n, s in (spec.get("typography") or {}).items() if isinstance(s, dict)]
    type_rows = "\n".join(
        f'      <div class="tr"><code>{n}</code><span style="font-size:min(34px,{s.get("fontSize")});'
        f'font-weight:{s.get("fontWeight")};letter-spacing:{s.get("letterSpacing")};'
        f'line-height:{s.get("lineHeight")}">Design is a token, not a taste</span></div>'
        for n, s in tsteps[:5])
    return f"""<!doctype html><html><head><meta charset="utf-8"><title>{title}</title><style>
:root {{
{css_vars(spec)}
}}
* {{ box-sizing: border-box; }}
body {{ margin:0; background:var(--c-canvas,#111); color:var(--c-ink,#eee);
  font-family:var(--t-body-family, system-ui), -apple-system, sans-serif;
  font-size:var(--t-body-size,16px); line-height:var(--t-body-lh,1.5); }}
.wrap {{ max-width:1120px; margin:0 auto; padding:var(--s-section,96px) var(--s-xl,32px); }}
.eyebrow {{ font-size:var(--t-eyebrow-size,13px); letter-spacing:var(--t-eyebrow-ls,.4px);
  text-transform:uppercase; color:var(--c-ink-subtle,#8a8f98); }}
h1 {{ font-size:min(72px,var(--t-display-lg-size,56px)); font-weight:var(--t-display-lg-weight,600);
  line-height:var(--t-display-lg-lh,1.1); letter-spacing:var(--t-display-lg-ls,-1.8px);
  margin:var(--s-md,16px) 0 var(--s-lg,24px); }}
.lead {{ font-size:var(--t-body-lg-size,18px); color:var(--c-ink-muted,#d0d6e0); max-width:62ch; }}
.btn {{ display:inline-block; margin-top:var(--s-xl,32px); background:var(--c-primary,#5e6ad2);
  color:var(--c-on-primary,#fff); font-size:var(--t-button-size,14px); font-weight:var(--t-button-weight,500);
  padding:10px 16px; border-radius:var(--r-md,8px); text-decoration:none; }}
.grid {{ display:grid; grid-template-columns:repeat(3,1fr); gap:var(--s-lg,24px); margin-top:var(--s-xxl,48px); }}
.card {{ background:var(--c-surface-1,#0f1011); border:1px solid var(--c-hairline,#23252a);
  border-radius:var(--r-lg,12px); padding:var(--s-lg,24px); }}
.card h3 {{ font-size:var(--t-card-title-size,22px); font-weight:var(--t-card-title-weight,500); margin:0 0 var(--s-xs,8px); }}
.card p {{ font-size:var(--t-body-sm-size,14px); color:var(--c-ink-subtle,#8a8f98); margin:0; }}
.sws {{ display:grid; grid-template-columns:repeat(auto-fill,minmax(150px,1fr)); gap:var(--s-sm,12px); margin-top:var(--s-xxl,48px); }}
.sw span {{ display:block; height:44px; border-radius:var(--r-sm,6px); border:1px solid var(--c-hairline,#23252a); }}
.sw b {{ display:block; font-size:11px; font-weight:500; margin-top:6px; }}
.sw code {{ font-size:10px; color:var(--c-ink-tertiary,#62666d); }}
.tr {{ border-top:1px solid var(--c-hairline,#23252a); padding:var(--s-md,16px) 0; display:flex; gap:var(--s-lg,24px); align-items:baseline; }}
.tr code {{ font-size:11px; color:var(--c-ink-subtle,#8a8f98); min-width:110px; }}
h2 {{ font-size:var(--t-headline-size,28px); font-weight:var(--t-headline-weight,600); margin:var(--s-section,96px) 0 0; }}
</style></head><body><div class="wrap">
<div class="eyebrow">{title} · built from DESIGN.md</div>
<h1>Every pixel here comes from the token file.</h1>
<p class="lead">Colours, type scale, radii and spacing were read from the brand's own DESIGN.md and turned into CSS custom properties. Nothing below was hand-picked: change the file, rebuild the page.</p>
<a class="btn" href="#">Primary action</a>
<div class="grid">
  <div class="card"><h3>Surface</h3><p>Panels use surface-1 with a hairline border, no shadow.</p></div>
  <div class="card"><h3>Type</h3><p>Display steps carry negative tracking; body stays at 1.5 line-height.</p></div>
  <div class="card"><h3>Accent</h3><p>One chromatic accent, reserved for the primary action and focus.</p></div>
</div>
<h2>Colour tokens</h2>
<div class="sws">
{swatches}
</div>
<h2>Type scale</h2>
{type_rows}
</div></body></html>"""

def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("design_md")
    ap.add_argument("--out", default="out/design-md-page.html")
    ap.add_argument("--title", default=None)
    a = ap.parse_args()
    text = Path(a.design_md).read_text(encoding="utf-8")
    spec = yaml.safe_load(text.split("---", 2)[1] if text.startswith("---") else text) or {}
    title = a.title or spec.get("name") or Path(a.design_md).parent.name
    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(page(spec, title), encoding="utf-8")
    print(json.dumps({
        "out": str(out.resolve()),
        "title": title,
        "colors": len(spec.get("colors") or {}),
        "type_steps": len(spec.get("typography") or {}),
        "radii": len(spec.get("rounded") or {}),
        "spacing": len(spec.get("spacing") or {}),
        "bytes": out.stat().st_size,
    }, indent=2))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
