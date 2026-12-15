#!/usr/bin/env python3
"""Use the awesome-free-ai-apis directory for a real keyless generation.

Reads the curated provider/model data, checks Kilo's live model catalog, then asks one
live free model for a generic German technical sentence. No secrets are read and no
private prompts are sent. The sentence is a draft candidate, never auto-published.
"""
import argparse
import datetime as dt
import json
from pathlib import Path
import subprocess
import time
import urllib.request
import urllib.error

REPO = Path("/opt/data/workspace/downloads/RitOnchain-awesome-free-ai-apis")
BASE = "https://ai-gateway.kilo.ai/api/v1"
TOPICS = [
    "DNS caching", "the TLS handshake", "an HTTP 304 response", "the TCP three-way handshake",
    "network address translation", "a DHCP lease", "a CDN edge cache", "public-key signatures",
    "a database index", "garbage collection in a managed runtime",
]
MODELS = ["nvidia/nemotron-3.5-lightning:free", "kilo-auto/free"]


def get_json(url: str):
    req = urllib.request.Request(url, headers={"User-Agent": "Hermes-Toolbox-Free-API/1.0", "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=45) as r:
        return json.loads(r.read())


def chat(model: str, prompt: str):
    body = json.dumps({
        "model": model,
        "messages": [{"role": "user", "content": prompt}],
        "max_tokens": 2048,
        "temperature": 0.2,
        "stream": False,
    }).encode()
    req = urllib.request.Request(BASE + "/chat/completions", data=body, method="POST", headers={
        "User-Agent": "Hermes-Toolbox-Free-API/1.0",
        "Content-Type": "application/json",
        "Accept": "application/json",
    })
    with urllib.request.urlopen(req, timeout=120) as r:
        return json.loads(r.read())


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--date", default=dt.date.today().isoformat())
    args = ap.parse_args()
    day = dt.date.fromisoformat(args.date)
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)

    providers = json.loads((REPO / "data/providers.json").read_text())
    models = json.loads((REPO / "data/models.json").read_text())
    provider_ids = {p["id"] for p in providers}
    api_models = [m for m in models if m["provider"] in provider_ids]
    local_models = [m for m in models if m["provider"] not in provider_ids]
    kilo_listed = [m["id"] for m in models if m["provider"] == "kilo-ai-gateway"]

    live = get_json(BASE + "/models")
    live_ids = {m.get("id") for m in live.get("data", [])}
    live_listed = [m for m in kilo_listed if m in live_ids]
    topic = TOPICS[day.toordinal() % len(TOPICS)]
    prompt = (
        f"Write one factual German sentence of at most 24 words explaining the mechanism of {topic}. "
        "No introduction, no hashtags, no English."
    )
    requested = MODELS[day.toordinal() % len(MODELS)]
    candidates = [requested] + [m for m in MODELS if m != requested]
    errors = []
    result = None
    started = time.time()
    for model in candidates:
        try:
            data = chat(model, prompt)
            message = data["choices"][0]["message"]
            content = (message.get("content") or "").strip()
            if not content:
                raise ValueError("blank content (reasoning consumed the completion budget)")
            result = {
                "provider": "kilo-ai-gateway",
                "model": model,
                "returned_model": data.get("model"),
                "content": content,
                "usage": data.get("usage"),
                "finish_reason": data["choices"][0].get("finish_reason"),
            }
            break
        except urllib.error.HTTPError as e:
            errors.append({"model": model, "status": e.code, "error": e.read(500).decode(errors="replace")})
        except Exception as e:
            errors.append({"model": model, "error": repr(e)})
    elapsed = round(time.time() - started, 3)
    if result is None:
        raise SystemExit(json.dumps({"ok": False, "errors": errors}))

    commit = subprocess.check_output(["git", "-C", str(REPO), "rev-parse", "HEAD"], text=True).strip()
    evidence = {
        "out": str(out), "tool": "awesome-free-ai-apis", "date": args.date,
        "source_commit": commit, "topic": topic,
        "provider_count": len(providers),
        "tiers": {t: sum(p["tier"] == t for p in providers) for t in ["permanent", "renewable", "trial"]},
        "api_model_routes": len(api_models), "local_model_routes": len(local_models),
        "kilo_listed_models": len(kilo_listed), "kilo_live_models": len(live_ids),
        "kilo_listed_live": len(live_listed), "latency_seconds": elapsed,
        "fallback_errors": errors, "generated_draft_not_published": True, **result,
    }
    out.write_text(json.dumps(evidence, ensure_ascii=False, indent=2) + "\n")
    out.with_suffix(".txt").write_text(result["content"] + "\n")
    print(json.dumps(evidence, ensure_ascii=False))


if __name__ == "__main__":
    main()