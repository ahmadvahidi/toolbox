# glossary-of-design — 531 Persian-named prompt styles, counted (2026-12-31)

Filed 2026-12-31 · source: https://github.com/alirezach/glossary-of-design ·
site: https://alirezach.github.io/glossary-of-design/
· licence (README, not the GitHub field): **CC BY-SA 4.0** for content, **MIT** for code.
· API at read time: 4★, 0 forks, created 2026-11-16, pushed 2026-11-30, size 43,499 KB.
· forwarded by the owner with the @RepoFA caption claiming "more than 530 styles".

## What it is

A Persian-first dictionary of named visual styles for image and video prompts. Every style carries
a Persian name, an English keyword to paste into a prompt, a sample image, family/form/needs tags,
and (for 169 of them) a ready prompt. Alongside it: 247 graphic-design terms and 22 multi-style
"recipes" (e.g. an event poster from `risograph` + `swiss-international-typographic-style`).

Static site + plain JSON. No build step needed, no server, no API key.

## Counted from the clone, not from the README

```
git clone --depth 1 https://github.com/alirezach/glossary-of-design.git   # 58 MB on disk
python3 - <<'EOF'
import json,pathlib
R=pathlib.Path("glossary-of-design")
s=json.loads((R/"data/styles.json").read_text())
print(len(s), sum(1 for x in s if x.get("prompt")), sum(1 for x in s if not (R/x["image"]).exists()))
EOF
```

| item | counted |
|---|---|
| styles | 531 |
| image files resolving on disk | 531 / 531 (0 missing) |
| styles with a ready `prompt` | 169 |
| design terms | 247 (18 categories, 4 sources: Lovart, Coursera, Canva, AI Scribbles) |
| recipes | 22 |
| kind | ai 464 · sample 39 · diagram 28 |
| region | world 485 · iran 46 |
| largest families | poster 59 · art-movement 49 · graphic-design 44 · photography 37 · illustration 36 · digital-aesthetic 35 · craft-material 32 · camera-movement 32 · lighting 28 |

Data sizes: `styles.json` 261,665 B · `terms.json` 70,998 B · `recipes.json` 9,191 B ·
`taxonomy.json` 5,971 B. Images folder 27 MB (`webp`, 640 px wide samples).

## Example records

```json
{"id":"blueprint-technical-drawing","name_fa":"بلوپرینت و ترسیم فنی","name_en":"Blueprint / Technical Drawing",
 "keyword":"blueprint technical drawing","family":"illustration","needs":["infographic","concept","editorial"],
 "image":"images/styles/blueprint-technical-drawing.webp","kind":"ai","region":"world"}
```
```json
{"id":"dolly-zoom","name_fa":"دالی زوم","keyword":"dolly zoom","family":"camera-movement",
 "kind":"diagram","prompt":"A student realizes they left a notebook on a bus …"}
```
Style fields: `id, name_fa, name_en, keyword, family, form[], needs[], image, kind, region, prompt?`.

## Our tool and wiring

- `glossary-of-design/tool/glossary.py` (inside the local clone, not upstream): `stats`,
  `search "<fa|en|family|needs>"` (all words AND, Persian or English), `pick --needs X --seed N`.
  Checked: `search blueprint` → 1 hit; `search isometric` → 2; `search نگارگری` → 4.
- Daily job in this repo: `tools/jobs/glossary_style.py`, registered as
  `JOBS["glossary-of-design"]` in `tools/toolbox_daily_use.py`. It writes a 3×3 contact sheet
  (`out/glossary-<date>.html`) from 9 styles chosen for our how-it-works videos, rotated by date:
  blueprint technical drawing · technical patent drawing · flat isometric illustration ·
  isometric pixel art · haft-rang tilework · Persian moarraq mosaic · Ilkhanid Persian miniature ·
  macro photography · dolly zoom.
- First artifact (2026-12-31): `docs/artifacts/glossary-of-design-2026-12-31/glossary-2026-12-31.png`
  (642,573 B) + the HTML (3,503 B). In the browser all 9 images loaded at 640 px natural width.
- Index verdict: `use` — `data/tools.json` entry, push `c250d0b` (225 entries checked 2026-12-31).

## Limits and what is still unknown

- Single author, 4 stars, no forks: the dataset is the value; do not expect the site to be
  maintained. If the clone disappears, the JSON is 0.35 MB and worth keeping.
- Licence: GitHub's own licence field is `null`; CC BY-SA 4.0 comes from the README. Commercial
  use is allowed with attribution and share-alike **on the dataset derivative** — the English
  keywords pasted into a prompt are facts, but a republished kit built from the JSON must be
  shared under the same licence.
- 362 of 531 styles have no ready prompt (only the keyword) — the keyword is the normal use.
- Untested: whether model output matches the sample images (samples were made with GPT Image and
  are explicitly "not a historical document" per the README).
