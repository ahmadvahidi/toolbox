# n8n-workflows: 2,061 automations, and the 698 you can actually import

Deep write-up of `Zie619/n8n-workflows` — what it is, how to run it, what it really contains, and the
measurement that turned "57k stars, 2,000+ ready workflows" into a number you can act on.

All figures measured on 2026-12-11 on the Hermes box (6 vCPU, no GPU, Node 26, Python 3.14).

---

## 1. What the repo is

A scrape of n8n's public template library, re-organised, plus a search application around it.

| | |
|---|---|
| repo | `Zie619/n8n-workflows` |
| stars / forks | 57,450 / 7,722 |
| licence | MIT |
| last push | 2026-06-24 (static dump, not maintained) |
| clone (`--depth 1`) | 54 MB |
| workflow JSON files | **2,061** across 188 category folders |
| nodes total | 30,774 |
| distinct integrations | 311 |

Layout:

```
workflows/<Category>/<id>_<Nodes>_<Trigger>_<Automation>.json   2,061 files
workflow_db.py        SQLite indexer (builds workflows.db on first run)
api_server.py         FastAPI: search, filters, download, Mermaid diagram per workflow
static/ templates/    the browse UI
Dockerfile, helm/, k8s/, docker-compose*.yml
```

`workflows.db` is **not** committed — the first `/api/workflows` call on a fresh clone answers
`{"detail":"Not Found"}` until `workflow_db.py --index` runs. That is the single most common
"the repo is broken" false alarm.

## 2. Running it

```bash
git clone --depth 1 https://github.com/Zie619/n8n-workflows.git
cd n8n-workflows
python3 -m venv .venv
.venv/bin/pip install -q fastapi "uvicorn[standard]" pydantic
.venv/bin/python workflow_db.py --index        # 2,061 processed, 0 errors, ~1.2 s
.venv/bin/python workflow_db.py --stats
.venv/bin/python -m uvicorn api_server:app --host 127.0.0.1 --port 8791
```

`--stats` after indexing:

```
Total workflows: 2061
Active: 215
Total nodes: 30774
Unique integrations: 311
Trigger types: {'Complex': 647, 'Manual': 582, 'Scheduled': 244, 'Webhook': 588}
```

Endpoints (note the path — there is no `/api/search`):

```bash
curl -s "http://127.0.0.1:8791/api/stats"
curl -s "http://127.0.0.1:8791/api/workflows?q=youtube&limit=5"   # 46 matches
curl -s "http://127.0.0.1:8791/api/workflows?q=telegram"           # 185 matches
curl -s "http://127.0.0.1:8791/api/integrations"
curl -s "http://127.0.0.1:8791/api/workflows/<filename>"           # detail
curl -s "http://127.0.0.1:8791/api/workflows/<filename>/diagram"   # Mermaid text
```

It is a browse UI, not a dependency: start it once for evidence, then use the offline index below and
kill it.

## 3. The measurement that matters: 33.9 % importable

An n8n workflow file is a graph: `nodes[]` plus `connections{source → {main: [[{node, type, index}]]}}`.
A file is importable only if every connection names a node that exists in the same `nodes[]` array —
otherwise the canvas opens with wires that end in nothing and every error branch is dead.

```python
names = {n["name"] for n in d["nodes"]}
for src, out in (d.get("connections") or {}).items():
    assert src in names, src
    for branch in out.get("main") or []:
        for c in branch or []:
            assert c["node"] in names, c["node"]
```

Over all 2,061 files:

| | files | share |
|---|---|---|
| clean (every connection resolves) | **698** | **33.9 %** |
| broken (≥1 dangling reference) | 1,363 | 66.1 % |

The broken ones carry:

- **27,524** connections to `error-handler-<uuid>` nodes that are not in the file,
- **6,200** connections to bare node UUIDs that are not in the file,
- 10 connections to plain names that are not in the file.

Cause: the scraper exported `connections` but dropped the error-handler subnodes and error-branch nodes
those connections point at. So "download it and click import" holds for a third of the library. The
remaining two thirds still open in n8n — but with dangling wires, no working error path, and a canvas
that lies about what the workflow does.

**Quote the fraction, not the star count.** This is the honest sentence: *2,061 workflows, 698 of which
pass a connection check, i.e. a third is cleanly importable.*

Useful shape of the library, from the same index:

- triggers — 1,500 node-triggered, 259 webhook, 215 scheduled, 87 manual
- most-requested credentials — `openAiApi` 579 files, `httpHeaderAuth` 239, `googleSheetsOAuth2Api` 238,
  `gmailOAuth2` 190, `telegramApi` 167, `googleDriveOAuth2Api` 154
- biggest categories — Manual 391, Splitout 194, Code 183, Http 176, Telegram 119, Wait 104

## 4. The offline index (`tools/n8nflow.py`)

Running the FastAPI app for every question is unnecessary: the metadata is ~1 MB for 2,061 rows.
`tools/n8nflow.py` builds a gzipped index and answers without a server.

```bash
python3 tools/n8nflow.py build  --src /path/to/n8n-workflows/workflows
python3 tools/n8nflow.py stats
python3 tools/n8nflow.py search telegram rss --limit 8
python3 tools/n8nflow.py show 0944_Telegram_Rssfeedread_Automation_Scheduled
python3 tools/n8nflow.py export 0944_Telegram_Rssfeedread_Automation_Scheduled \
        --src /path/to/n8n-workflows/workflows --dest out/n8n-starter-pack
```

`export` runs the connection check, copies the file only if it is clean, and prints the credential
types it needs:

```
ok   out/n8n-starter-pack/rss-telegram.json  (19 nodes, creds: telegramApi)
INVALID: connection from unknown node '34823384-…'; connection to unknown node 'error-handler-…'
```

Search ranks name hits above description hits above node-type hits and requires every term to match
somewhere, so `search telegram rss` returns only workflows that touch both.

Index content per row: `file`, `category`, `name`, `description`, `active`, `nodes`, `node_types`,
`integrations`, `credentials`, `trigger`.

## 5. What shipped from it

`out/n8n-starter-pack/` — 8 workflows, all from the 698 clean set, chosen for a video-publishing
pipeline:

| file | nodes | creds | why |
|---|---|---|---|
| `rss-telegram.json` | 19 | telegramApi | RSS → Telegram router, closest to a publish-notify loop |
| `rssfeedread-workflow.json` | 12 | telegramApi | minimal scheduled RSS → Telegram |
| `n8n-youtube-channel-advanced-rss-feeds-generator.json` | 21 | — | per-channel video RSS without an API key |
| `automatically-update-youtube-video-descriptions-with-inserte.json` | 10 | — | sheet-driven description/link update on uploads |
| `youtube-to-raindrop.json` | 7 | youTubeOAuth2Api, raindropOAuth2Api | YouTube trigger + external write |
| `get-only-new-rss-with-photo.json` | 6 | — | "only new items" + image extraction from RSS |
| `telegramtrigger-workflow.json` | 5 | telegramApi | smallest working Telegram trigger |
| `googlesheets-workflow.json` | 5 | googleSheetsOAuth2Api | minimal Sheets loop |

Plus `manifest.json` (machine-readable: source file, name, nodes, trigger, credentials) and a README
carrying the 698/2,061 figure.

Import: n8n → Workflows → ⋯ → **Import from File** → set the credential the manifest names → execute the
trigger step. Everything arrives inactive, which is correct before credentials exist.

## 6. Getting n8n itself running (the trap)

`npm install n8n@latest` succeeds — 2,271 packages, ~2.9 GB — and then the CLI dies before reading a file:

```
Error: There was an error initializing DB
SQLite package has not been found installed. Try to install it: npm install sqlite3 --save
DriverPackageNotInstalledError ...
```

Diagnosis, in this order:

1. `require('sqlite3')` → `Error: Could not locate the bindings file` — the native
   `node_sqlite3.node` was never built or downloaded.
2. Why: **npm ≥ 11/12 blocks dependency install scripts by default.** The install log says it plainly —
   `15 packages had install scripts blocked because they are not covered by allowScripts`, and
   `sqlite3@5.1.7 (install: prebuild-install -r napi || node-gyp rebuild)` is one of them. Without its
   install hook, `node_modules/sqlite3` is a JavaScript shell with no binary.

Fix:

```bash
npm install-scripts approve sqlite3 && npm rebuild sqlite3     # per-project, npm ≥ 11
node -e "require('sqlite3'); console.log('ok')"
```

Measured on a minimal install (sqlite3@6.0.1, npm 12.2.2, Node 26.12.1):

```
npm install sqlite3                  → require('sqlite3') → "Could not locate the bindings file"
npm install-scripts approve sqlite3  → "Approved sqlite3"
npm rebuild sqlite3                  → "rebuilt dependencies successfully"
                                     → require('sqlite3') → OK
```

Or skip npm entirely — Docker is the supported path and avoids the native-module lottery:

```bash
docker run -it --rm -p 5678:5678 -v n8n_data:/home/node/.n8n docker.n8n.io/n8nio/n8n
docker exec -it <container> n8n import:workflow --input=/data/rss-telegram.json
```

**The generalisable lesson:** when a Node package fails with "native bindings missing", read the npm
install *warnings* before blaming the Node version. `npm 12` printing `install-scripts blocked` is the
cause; an unbounded "not compatible with Node 26" is a guess that costs an hour.

## 7. Keeping it current

`tools/jobs/n8nflow_refresh.py` (wired into `tools/toolbox_daily_use.py` as the `n8n-workflows` job):

```bash
python3 tools/jobs/n8nflow_refresh.py --topic telegram --out out/n8n-refresh-2026-12-11.txt
```

It clones/pulls a mirror at `/opt/data/workspace/repo-cache/n8n-workflows`, rebuilds the index, reports
new files since the last index, counts importable candidates for the topic and exports the best one to
`out/n8n-daily/`. First run output:

```
# n8n-workflows refresh 2026-12-11
repo sync: cloned
workflows indexed: 2061 (new since last index: 0)
topic: telegram -> importable candidates: 35
exported: rss-telegram (19 nodes, creds: telegramApi) -> out/n8n-daily/2026-12-11-telegram-rss-telegram.json
```

## 8. Verdict

**`use` — as a template library, not as a product.**

- Worth it: 698 importable workflows and 311 integrations' worth of worked wiring examples, MIT, zero
  cost, and a search index that answers "what does an RSS→Telegram flow look like" in 0.4 s.
- Not worth it as anything else: 66 % of files are structurally broken, nothing upstream has moved since
  June, and every workflow still needs its credentials configured and its logic read before it can run —
  which is also the only way to learn what it does.
- Never quote the reel's framing unqualified. *"2,000+ ready automations, one-click import"* is a count,
  and the count of usable ones is 698.
