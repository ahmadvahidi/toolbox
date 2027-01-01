#!/usr/bin/env python3
"""toolbox_daily_use.py — picks the day's toolbox tool and turns it into a real artifact.

The owner's standing order (2026-11-23): every tool in the toolbox is used in its slot —
each one at its own time, in the best place or the best combination — and the result is stored
and commented, so all sides of a video carry evidence.

Rotation: one tool per day from the `use` verdicts, advanced deterministically by date, so the
same tool is not used twice until the list is exhausted.

    python3 toolbox_daily_use.py plan           # today's tool + what to produce (no work)
    python3 toolbox_daily_use.py run [--dry]    # do it, append to state.json, print a summary
"""
import argparse
import datetime as dt
import json
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOOLS = os.path.join(ROOT, "data", "tools.json")
STATE = os.path.join(ROOT, "data", "daily-use.json")
KIT = "/opt/data/workspace/codevember-kit"
PY_SKILLS = "/opt/data/skills/.venv/bin/python"
AGNES_PY = "/opt/data/home/.venvs/agnes/bin/python"

# tool name -> concrete, verifiable unit of work on this box
JOBS = {
    "dnstm": {
        "what": "end-to-end DNS tunnel check on DE1: vaydns-client -> :53/udp -> SOCKS -> egress IP + 1 MB download",
        "cmd": ["python3", os.path.join(ROOT, "tools", "jobs", "dnstm_health.py"),
                "--out", os.path.join(ROOT, "out", "dnstm-health-{date}.json")],
    },
    "glossary-of-design": {
        "what": "9-style contact sheet from alirezach/glossary-of-design (531 styles, Persian name + English keyword), rotates by date",
        "cmd": ["python3", os.path.join(ROOT, "tools", "jobs", "glossary_style.py"),
                "--out", os.path.join(ROOT, "out", "glossary-{date}.html")],
    },
    "sprite-normals": {
        "what": "one normal map + relit comparison panel from the newest diorama frame",
        "cmd": [PY_SKILLS, os.path.join(ROOT, "tools", "jobs", "sprite_normals.py"),
                "--out", os.path.join(ROOT, "out", "normals-{date}.jpg")],
        "topic_cycle": ["diorama-frame"],
    },
    "blender-skills": {
        "what": "one vertical 720x1280 Cycles render from a real bpy scene (hero prop, 3-point light)",
        "cmd": [PY_SKILLS, os.path.join(ROOT, "tools", "jobs", "blender_skills.py"),
                "--out", os.path.join(ROOT, "out", "blender-{date}.png")],
        "topic_cycle": ["hero-prop"],
    },
    "MifBlender": {
        "what": "one vertical 1080x1920 Cycles plate built ONLY through the MCP bridge (typed, "
                "validated tool calls; scene rotates by day), 15/15 calls read back",
        "cmd": ["/opt/data/workspace/mifblender-venv/bin/python",
                os.path.join(ROOT, "tools", "jobs", "mifblender_plate.py"),
                "--out", os.path.join(ROOT, "out", "mifblender-{date}.png")],
    },
    "awesome-design-md": {
        "what": "one DESIGN.md token file from VoltAgent/awesome-design-md (134 brands) rendered "
                "into a real page by tools/design_md.py; brand rotates by day",
        "cmd": [PY_SKILLS, os.path.join(ROOT, "tools", "jobs", "design_md_page.py"),
                "--out", os.path.join(ROOT, "out", "designmd-{date}.html")],
    },
    "cpp-3d-styles": {
        "what": "one 2.5 s clip from petergpt/cpp-3d-styles (630 dependency-free C++ film styles, "
                "software rasteriser); style rotates by date over the library's own index.sqlite",
        "cmd": [PY_SKILLS, os.path.join(ROOT, "tools", "jobs", "cpp_3d_style.py"),
                "--out", os.path.join(ROOT, "out", "cpp3d-{date}.mp4")],
    },
    "ClaudeAnimationBase": {
        "what": "one full-res 1920x1080 still from the p5.brush Clawd kit (headless Chrome on "
                "SwiftShader, acted moment rotates by day) — the painting/thumbnail lane, "
                "not the 19 s-per-frame video path",
        "cmd": [PY_SKILLS, os.path.join(ROOT, "tools", "jobs", "claude_anim.py"),
                "--out", os.path.join(ROOT, "out", "claude-anim-{date}.png")],
    },
    "code-animation-prompts": {
        "what": "one 1080x1920 plate from a verified style in the mirrored 341-style library "
                "(Canvas 2D + headless Chrome, style rotates by day, never twice in a row)",
        "cmd": [PY_SKILLS, os.path.join(ROOT, "tools", "jobs", "animation_style.py"),
                "--out", os.path.join(ROOT, "out", "animstyle-{date}.mp4")],
    },
    "Codevember 2026": {
        "what": "one clean 1080x1920 plate from today's scene",
        "cmd": [PY_SKILLS, f"{KIT}/codevember_capture.py", "{scene}", "--still", "--t0", "12",
                "--out", f"{KIT}/out/{{date}}-{{scene}}.png"],
        "scene_cycle": True,
    },
    "Animation Handbook": {
        "what": "one clean 1080x1920 plate from one zero-dependency handbook effect (real browser render)",
        "cmd": [PY_SKILLS, "/opt/data/workspace/animation-handbook-kit/effect_plate.py",
                "{effect}", "--still", "--out",
                os.path.join(ROOT, "out", "handbook-{date}-{effect}.png")],
        # only effects that survive the plate crop (stage fills the frame, no furniture)
        "effect_cycle": ["aurora", "fire-effect", "particle-constellation", "plasma",
                         "flow-field", "starfield", "mesh-gradient", "topographic-lines",
                         "volumetric-smoke", "liquid-glass", "gpgpu-particle-system",
                         "webgl-shader-animation"],
    },
    "PixiJS": {
        "what": "one still from the layered cross-section explainer (PixiJS scene rendered by headless Chrome "
                "at a pure-function moment); the engine phase rotates by day",
        "cmd": [PY_SKILLS, os.path.join(ROOT, "tools", "jobs", "pixi_cross_section.py"),
                "--out", os.path.join(ROOT, "out", "xsection-{date}.png")],
    },
    "sculta": {
        "what": "one watertight mechanism plate (GLB + STL + studio quad PNG) from the 3.2 MB "
                "pure-Rust headless modeller; hex flange / bracket / gear drive rotate by day",
        "cmd": [PY_SKILLS, os.path.join(ROOT, "tools", "jobs", "sculta_plate.py"),
                "--out", os.path.join(ROOT, "out", "sculta-{date}.png")],
        "scene_cycle": ["bracket", "flange", "gear"],
    },
    "Pocket TTS": {
        "what": "one German narration line spoken by the local 100M CPU model (mp3 + measured duration/RTF)",
        "cmd": [PY_SKILLS, os.path.join(ROOT, "tools", "jobs", "pocket_tts.py"),
                "--out-dir", os.path.join(ROOT, "out")],
    },
    "llama.cpp": {
        "what": "local-model sanity run (prompt -> answer) proving the stack still answers",
        "cmd": None,
    },
    "prompts.chat": {
        "what": "search the prompt library for the day's topic and save the best 5",
        "cmd": [PY_SKILLS, "/opt/data/workspace/prompts-cli/pmcp.py",
                "search", "{topic}", "-n", "5"],
        # topic rotates with the date, same idea as the Codevember scenes
        "topic_cycle": ["cinematic lighting", "code animation", "product photography",
                        "explainer video", "youtube thumbnail"],
        "save": os.path.join(ROOT, "data", "notes", "prompts-{date}.md"),
    },
    "pixelart-gaussiansplat": {
        "what": "one vertical 1080x1920 pixel-art plate (48 frames, nearest 2x) from a coded 3D scene",
        "cmd": [PY_SKILLS, os.path.join(ROOT, "tools", "jobs", "pixelart_plate.py"),
                "--scene", "{scene}", "--out", os.path.join(ROOT, "out", "pixelart-{date}.mp4")],
        # only the scenes the repo generates itself: hello/lighthouse/shrine/caravan.
        # the converted Kervan models (minotaur, toad, vulture, hyena, dragon shield) are
        # outside the MIT licence and must not end up in an published artifact.
        "scene_cycle": ["hello", "lighthouse"],
    },
    "shapeshift-labs-ink-studio": {
        "what": "one vertical pixel-art splat clip (CPU-rendered APNG -> mp4, no browser) from a "
                "scene that rotates by day",
        "cmd": [PY_SKILLS, os.path.join(ROOT, "tools", "jobs", "ink_splat.py"),
                "--scene", "{scene}", "--to", "4", "--fps", "12",
                "--out", os.path.join(ROOT, "out", "inksplat-{date}.mp4")],
        "scene_cycle": ["watcher", "idol", "bench", "cabinet"],
    },
    "n8n-workflows": {
        "what": "pull Zie619/n8n-workflows, rebuild the local index, export one connection-valid "
                "workflow for the day's topic (2,061 workflows, only 34% importable as-is)",
        "cmd": [PY_SKILLS, os.path.join(ROOT, "tools", "jobs", "n8nflow_refresh.py"),
                "--topic", "{topic}", "--out",
                os.path.join(ROOT, "out", "n8n-refresh-{date}.txt")],
        "topic_cycle": ["telegram", "youtube", "instagram", "rss", "googlesheets", "openai"],
    },
    "GemJam": {
        "what": "one offline-rendered 8-bar jazz-trio preset (samples + gain rules from "
                "googlecreativelab/agent-skills gemjam); track rotates by date",
        "cmd": [PY_SKILLS, os.path.join(ROOT, "tools", "jobs", "gemjam_render.py"),
                "--out", os.path.join(ROOT, "out", "gemjam-{date}.wav"), "--date", "{date}"],
    },
    "ffmpeg-skill": {
        "what": "one Reels delivery from a real clip (540x960 -> 1080x1920, 15 s trim, -14 LUFS) "
                "plus the skill's own delivery check and a contact sheet",
        "cmd": [PY_SKILLS, os.path.join(ROOT, "tools", "jobs", "ffmpeg_skill.py"),
                "--out", os.path.join(ROOT, "out", "reels-{date}.mp4")],
    },
    "FFmpeg": {
        "what": "one 1080x1920 H.264 delivery encoded directly with the ffmpeg binary, plus the "
                "measured veryfast-vs-medium cost (encode fps, size, VMAF) and a poster frame",
        "cmd": [PY_SKILLS, os.path.join(ROOT, "tools", "jobs", "ffmpeg_encode.py"),
                "--out", os.path.join(ROOT, "out", "ffmpeg-encode-{date}.mp4")],
    },
    "pixelfx": {
        "what": "one code-drawn pixel effect (rotates by day) rendered to a dated mp4 — real footage for a short",
        "cmd": [PY_SKILLS, os.path.join(ROOT, "tools", "jobs", "pixelfx.py"),
                "--out", os.path.join(ROOT, "out", "pixelfx-{date}.mp4")],
    },
    "SCRAPSODY": {
        "what": "one 1080x1920 plate from the rebuilt fire-spread sim (spread, embers, collapse, smoke, water)",
        "cmd": [PY_SKILLS, os.path.join(ROOT, "tools", "jobs", "fire_spread.py"),
                "--out", os.path.join(ROOT, "out", "fire-spread-{date}.mp4"), "--frames", "660"],
    },
    "leira-pixelfx": {
        "what": "one 1080x1920 plate from an MIT/CC0 Leira PixelFX sprite export (rotates over exports/)",
        "cmd": [PY_SKILLS, os.path.join(ROOT, "tools", "jobs", "leira_pixelfx.py"),
                "--out", os.path.join(ROOT, "out", "leira-plate-{date}.mp4")],
    },
    "yt-dlp": {
        "what": "one licence-safe 12 s 720p section (CC-BY open movie) + metadata JSON + "
                "poster frame — the source-intake step every reel/fact-check/B-roll depends on",
        "cmd": [PY_SKILLS, os.path.join(ROOT, "tools", "jobs", "yt_dlp.py"),
                "--out", os.path.join(ROOT, "out", "ytdlp-{date}.mp4"), "--date", "{date}"],
    },
    "PySceneDetect": {
        "what": "cut map of the newest real clips in out/ (scene starts, shot lengths) + "
                "contact sheet of every shot start — the input for yt-edit / yt-shorts",
        "cmd": [PY_SKILLS, os.path.join(ROOT, "tools", "jobs", "pyscenedetect_cuts.py"),
                "--clip", "auto", "--out", os.path.join(ROOT, "out", "cuts-{date}.jpg")],
    },
    "hyperframes": {
        "what": "one checked 5 s portrait HTML/GSAP composition, topic and palette rotate by date",
        "cmd": [PY_SKILLS, os.path.join(ROOT, "tools", "jobs", "hyperframes_daily.py"),
                "--out", os.path.join(ROOT, "out", "hyperframes-{date}.mp4"), "--date", "{date}"],
    },
    "OpenMontage": {
        "what": "one zero-key OpenMontage demo rendered through its own Remotion pipeline",
        "cmd": [PY_SKILLS, os.path.join(ROOT, "tools", "jobs", "openmontage_demo.py"),
                "--out", os.path.join(ROOT, "out", "openmontage-{date}.mp4")],
    },
    "video-shotcraft": {
        "what": "a rotating 3 s window from the real Ink Press 1080p template",
        "cmd": [PY_SKILLS, os.path.join(ROOT, "tools", "jobs", "video_shotcraft.py"),
                "--out", os.path.join(ROOT, "out", "shotcraft-{date}.mp4")],
    },
    "remotion-skills": {
        "what": "one 3 s composition rendered with the installed official Remotion agent skills",
        "cmd": [PY_SKILLS, os.path.join(ROOT, "tools", "jobs", "remotion_skills.py"),
                "--out", os.path.join(ROOT, "out", "remotion-skills-{date}.mp4")],
    },
    "stickman-video-director": {
        "what": "one complete code-engine stickman clip, alternating two bundled examples",
        "cmd": [PY_SKILLS, os.path.join(ROOT, "tools", "jobs", "stickman_director.py"),
                "--out", os.path.join(ROOT, "out", "stickman-{date}.mp4"), "--date", "{date}"],
    },
    "claude-animated-shorts": {
        "what": "alternate a synthesized 67.5 s score and frame-by-frame QA of the newest real clip",
        "cmd": [PY_SKILLS, os.path.join(ROOT, "tools", "jobs", "cartoon_shorts.py"),
                "--out", os.path.join(ROOT, "out", "cartoon-shorts-{date}"), "--date", "{date}"],
    },
    "seedance2-skill": {
        "what": "one constraint-checked 15 s Seedance prompt; topic rotates by date",
        "cmd": [PY_SKILLS, os.path.join(ROOT, "tools", "jobs", "seedance_prompt.py"),
                "--out", os.path.join(ROOT, "out", "seedance-prompt-{date}.txt")],
    },
    "LivLiv Player": {
        "what": "one 3 s talking-avatar clip with the owner's own PNGTuber, mouth driven by the real audio envelope",
        "cmd": [PY_SKILLS, os.path.join(ROOT, "tools", "jobs", "livliv_avatar.py"),
                "--out", os.path.join(ROOT, "out", "livliv-{date}.mp4")],
    },
    "awesome-free-ai-apis": {
        "what": "live directory check + one keyless Kilo generation for a German mechanism draft",
        "cmd": [PY_SKILLS, os.path.join(ROOT, "tools", "jobs", "free_ai_api_directory.py"),
                "--out", os.path.join(ROOT, "out", "free-ai-api-{date}.json"), "--date", "{date}"],
    },
    "auto-editor": {
        "what": "one silence-cut proof on real footage: 2 s padding at each end, measured removal",
        "cmd": [PY_SKILLS, os.path.join(ROOT, "tools", "jobs", "auto_editor_silence.py"),
                "--out", os.path.join(ROOT, "out", "auto-editor-{date}.mp4"), "--date", "{date}"],
    },
    "ui-ux-pro-max-skill": {
        "what": "one local design system plus a real HTML preview from the 194-profile UI/UX catalogue",
        "cmd": [PY_SKILLS, os.path.join(ROOT, "tools", "jobs", "design_skill_daily.py"),
                "uiux", "--out", os.path.join(ROOT, "out", "design-skills", "{date}",
                                              "ui-ux-pro-max-{date}")],
    },
    "taste-skill": {
        "what": "one art-directed palette, type pairing and hero layout from Taste Skill's deterministic dealer",
        "cmd": [PY_SKILLS, os.path.join(ROOT, "tools", "jobs", "design_skill_daily.py"),
                "taste", "--out", os.path.join(ROOT, "out", "design-skills", "{date}",
                                               "taste-skill-{date}")],
    },
    "impeccable": {
        "what": "one deterministic design-quality scan of a real HTML surface, findings saved as JSON",
        "cmd": [PY_SKILLS, os.path.join(ROOT, "tools", "jobs", "design_skill_daily.py"),
                "impeccable", "--out", os.path.join(ROOT, "out", "design-skills", "{date}",
                                                    "impeccable-{date}.json")],
    },
    "Google Flow": {
        "what": "one local study of a rotating Flow style suffix (exact prompt + 4 s MP4); not Veo output",
        "cmd": ["/opt/data/scripts/flow-style-daily.sh"],
    },
    "agnes-video-generator": {
        "what": "one German narrated 1080x1920 short from the Agnes manuscript pipeline: real Edge TTS "
                "+ word-cue SRT + burn-in + concat over a real shot from data/shots, with only the "
                "three paid API boundaries (chat/image/video) served by the repo's own mock - "
                "no Agnes key on this box yet, so the AI shot itself is not exercised",
        "cmd": [AGNES_PY, os.path.join(ROOT, "tools", "jobs", "agnes_pipeline.py"),
                "--out", os.path.join(ROOT, "out", "agnes-{date}.mp4")],
        "topic_cycle": ["Zahnradgetriebe", "TCP-Handshake", "Wasserschlag"],
    },
}
JOBS.setdefault("spritefusion-sprite-normals", JOBS["sprite-normals"])   # index name != JOBS key


def load_tools():
    d = json.load(open(TOOLS))
    return d["tools"]


def pick(today):
    cands = [t["name"] for t in load_tools() if t.get("verdict") == "use"]
    if not cands:
        return None
    idx = today.toordinal() % len(cands)
    return cands[idx]


def scene_for(today):
    """Cycle the 23 Codevember scenes by day number, so the plate rotates."""
    st = os.path.join(KIT, "state.json")
    if not os.path.exists(st):
        return None
    scenes = sorted(json.load(open(st))["scenes"], key=lambda s: s["day"])
    if not scenes:
        return None
    have = [s for s in scenes if (s.get("gif_bytes") or 0) > 0]
    pick = have[today.toordinal() % len(have)]
    return pick["id"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("mode", choices=["plan", "run"])
    ap.add_argument("--dry", action="store_true")
    a = ap.parse_args()
    today = dt.date.today()
    name = pick(today)
    job = JOBS.get(name or "", None)
    print(f"{today} => {name}")
    if not name:
        sys.exit("no 'use' tools in the index")
    if not job:
        print("  no wired job for this tool yet: record it, do not fake a run")
        return 0
    cmd = job["cmd"]
    if cmd and job.get("scene_cycle"):
        cyc = job["scene_cycle"]
        if cyc is True:            # Codevember: scenes come from the kit's state.json
            scene = scene_for(today)
            if not scene:
                sys.exit("codevember-kit has no material yet (run codevember_material.py sync)")
        else:                      # a per-job list of scene ids (pixelart-gaussiansplat, ink-studio)
            scene = cyc[today.toordinal() % len(cyc)]
        cmd = [c.replace("{scene}", scene).replace("{date}", today.isoformat()) for c in cmd]
        os.makedirs(os.path.join(ROOT, "out"), exist_ok=True)
    if cmd and job.get("effect_cycle"):
        cyc = job["effect_cycle"]
        effect = cyc[today.toordinal() % len(cyc)]
        cmd = [c.replace("{effect}", effect).replace("{date}", today.isoformat()) for c in cmd]
        os.makedirs(os.path.join(ROOT, "out"), exist_ok=True)
    if cmd and job.get("topic_cycle"):
        cyc = job["topic_cycle"]
        topic = cyc[today.toordinal() % len(cyc)]
        cmd = [c.replace("{topic}", topic).replace("{date}", today.isoformat()) for c in cmd]
    else:
        topic = "-"
    cmd = [c.replace("{date}", today.isoformat()) for c in cmd] if cmd else cmd
    print("  what:", job["what"])
    print("  cmd :", " ".join(cmd) if cmd else "(not runnable here)")
    if a.mode == "plan" or not cmd:
        return 0
    if a.dry:
        return 0
    r = subprocess.run(cmd, capture_output=True, text=True)
    print(r.stdout.strip()[-600:] or r.stderr.strip()[-600:])
    out_path = cmd[-1] if cmd else None
    evidence = None
    for line in reversed(r.stdout.strip().splitlines()):
        try:
            j = json.loads(line)
        except ValueError:
            continue
        if isinstance(j, dict) and j.get("out"):
            out_path = j["out"]
            evidence = j
            break
    rec = {"date": today.isoformat(), "tool": name, "what": job["what"],
           "cmd": cmd, "rc": r.returncode, "out": out_path}
    if evidence:
        # keep the job's measured numbers with the run: a path alone proves nothing later
        rec["evidence"] = {k: v for k, v in evidence.items() if k != "out"}
    if job.get("save") and r.returncode == 0:
        # the run only counts if it leaves something readable behind
        path = job["save"].replace("{date}", today.isoformat()).replace("{topic}", topic)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(f"# {name} — {today.isoformat()}\n\n"
                     f"topic: `{topic}` · query: `{' '.join(cmd)}`\n\n"
                     f"```\n{r.stdout.strip()}\n```\n")
        rec["out"] = path
        print("  saved:", path)
    hist = json.load(open(STATE)) if os.path.exists(STATE) else []
    hist.append(rec)
    json.dump(hist, open(STATE, "w"), indent=1)
    return r.returncode


if __name__ == "__main__":
    sys.exit(main())
