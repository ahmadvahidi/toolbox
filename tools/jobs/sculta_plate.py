#!/usr/bin/env python3
"""sculta_plate.py — one mechanism plate per day from the Sculta/forma binary.

Sculta (wrong-nebula/sculta) is a pure-Rust headless modelling engine for agents: the same
job we used to do with the 953 MB bpy/Blender stack, in a 3.2 MB static binary with a
declarative `.forma` pipe language, a CLI and an MCP server.

The job writes a small parametric plate, evaluates it in STRICT mode (watertight manifold
required), exports GLB + STL, renders the studio quad preview and prints one JSON evidence
line: the scene id, the eval milliseconds, the part/vertex counts, the watertight verdict
and the artifact paths. Scene rotates by day so consecutive runs differ.

    python3 tools/jobs/sculta_plate.py --out out/sculta-YYYY-MM-DD.png [--scene gear]
"""
import argparse
import datetime as dt
import json
import os
import subprocess
import sys
import tempfile

FORMA = "/opt/data/workspace/sculta/forma"

# name -> the .forma source. Scene rotates by date ordinal.
SCENES = {
    "gear": """
units("mm")
plate = box(140,70,8) | bevel(top_rim, 2, segs=2) | cut(cyl(3.6,20), at=(-15,0,0)) | cut(cyl(3.6,20), at=(15.75,0,0)) | mat("plate", color=(0.18,0.20,0.23), metallic=0.7, roughness=0.35)
ga = gear(24, m=1.5, h=10, bore=4) | move(-15,0,9) | mat("steel", color=(0.72,0.75,0.78), metallic=0.9, roughness=0.25)
gb = gear(16, m=1.5, h=10, bore=4) | rot(0,0,11.25) | move(15.75,0,9) | mat("brass", color=(0.80,0.62,0.26), metallic=0.9, roughness=0.3)
sa = cyl(3.4,26) | move(-15,0,6) | mat("shaft", color=(0.65,0.67,0.70), metallic=0.95, roughness=0.2)
sb = cyl(3.4,26) | move(15.75,0,6) | mat("shaft", color=(0.65,0.67,0.70), metallic=0.95, roughness=0.2)
crank = box(26,6,4) | bevel(all, 1, segs=1) | move(-15,0,15) | mat("handle", color=(0.85,0.35,0.12), metallic=0.2, roughness=0.6)
knob = cyl(3,14) | move(-28,0,15) | mat("knob", color=(0.12,0.12,0.14), roughness=0.8)
""",
    "flange": """
units("mm")
body = cyl(60,14,segs=6) | bevel(top_rim, 1.2, segs=2) | cut(cyl(26,16)) | mat("body", color=(0.55,0.58,0.62), metallic=0.85, roughness=0.3)
bolts = cyl(4.5,10) | radial(6, r=46) | move(0,0,4) | mat("bolts", color=(0.75,0.77,0.80), metallic=0.95, roughness=0.2)
""",
    "bracket": """
units("mm")
base = box(80,50,10) | bevel(all, 2, segs=2) | mat("base", color=(0.30,0.32,0.36), metallic=0.7, roughness=0.4)
upright = box(12,50,60) | move(-34,0,10) | mat("arm", color=(0.62,0.64,0.68), metallic=0.85, roughness=0.3)
boss = cyl(16,12) | cut(cyl(8,14)) | rot(0,90,0) | move(6,0,45) | mat("boss", color=(0.80,0.62,0.26), metallic=0.9, roughness=0.3)
rib = box(30,8,10) | move(-20,0,8) | mat("rib", color=(0.30,0.32,0.36), metallic=0.7, roughness=0.4)
""",
}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True, help="PNG path (GLB/STL land beside it)")
    ap.add_argument("--scene", choices=sorted(SCENES), default=None)
    args = ap.parse_args()

    if not os.access(FORMA, os.X_OK):
        print(json.dumps({"ok": False, "error": f"forma binary missing at {FORMA}"}))
        return 2

    today = dt.date.today()
    name = args.scene or sorted(SCENES)[today.toordinal() % len(SCENES)]
    out = os.path.abspath(args.out)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    stem = os.path.splitext(out)[0]

    with tempfile.TemporaryDirectory() as td:
        src = os.path.join(td, f"{name}.forma")
        with open(src, "w") as fh:
            fh.write(SCENES[name])

        glb, stl = stem + ".glb", stem + ".stl"
        r = subprocess.run(
            [FORMA, "eval", "--scene", "--json", "--out", glb, "--render", out, "--size", "900", src],
            capture_output=True, text=True, timeout=300,
        )
        if r.returncode != 0:
            print(json.dumps({"ok": False, "scene": name, "exit": r.returncode,
                              "error": (r.stderr or r.stdout)[-800:]}, indent=1))
            return 1
        obs = json.loads(r.stdout)
        subprocess.run([FORMA, "eval", "--scene", "--out", stl, src],
                       capture_output=True, text=True, timeout=300)

    parts = obs.get("parts", {})
    evidence = {
        "ok": bool(obs.get("ok")),
        "scene": name,
        "elapsed_ms": round(obs.get("elapsed_ms", 0), 2),
        "parts": len(parts),
        "verts": sum(p["verts"] for p in parts.values()),
        "tris": sum(p["tris"] for p in parts.values()),
        "all_watertight": all(p["watertight"] for p in parts.values()),
        "non_manifold_edges": sum(p["non_manifold_edges"] for p in parts.values()),
        "warnings": obs.get("warnings", []),
        "out": out,
        "glb": glb if os.path.exists(glb) else None,
        "stl": stl if os.path.exists(stl) else None,
        "glb_bytes": os.path.getsize(glb) if os.path.exists(glb) else None,
        "date": today.isoformat(),
    }
    print(json.dumps(evidence, indent=1))
    return 0 if evidence["ok"] and evidence["all_watertight"] else 1


if __name__ == "__main__":
    sys.exit(main())
