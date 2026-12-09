#!/usr/bin/env python3
"""mifblender_plate.py — the wired job for mifsopo1/MifBlender.

MifBlender drives a RUNNING Blender through an MCP server with 741 typed, checked tools.
The point of this job is not the picture — it is the route: every object, material, light
and camera below is created by a tool call over the bridge, each one validated before it
ran and read back after, and the render is then stat'd off disk.

    python3 tools/jobs/mifblender_plate.py --out out/mifblender-2026-12-09.png [--scene ring]

If no Blender is listening on the bridge port, the job starts one headless
(`blender -b --python-expr "import MifBlender; MifBlender.serve_forever()"`), waits for the
port, and stops it again at the end. The last stdout line is one JSON evidence record.

Needs: Blender on this box (BLENDER env or /opt/data/blender/blender), the libSM/libICE/libGL
debs extracted to LD root (Blender needs them here — no root to install system packages), and
a python that has mifblender-mcp + mcp (default /opt/data/workspace/mifblender-venv/bin/python).
"""
import argparse
import json
import os
import shutil
import socket
import subprocess
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PY = os.environ.get("MIF_PY", "/opt/data/workspace/mifblender-venv/bin/python")
BLENDER = os.environ.get("BLENDER", "/opt/data/blender/blender")
LD_ROOT = os.environ.get("BLENDER_LD_ROOT", "/opt/data/cache/scratch/localroot")
PORT = int(os.environ.get("MIF_BLENDER_PORT", "8792"))

# three scenes that rotate by day; each is (name, [tool calls]) — plain numbers, nothing random
SCENES = {
    "gate": [
        ("bl_create_primitive", {"kind": "plane", "name": "Floor", "size": 40}),
        ("bl_create_primitive", {"kind": "cube", "name": "PierL", "size": 3, "location": [-5, 0, 3]}),
        ("bl_create_primitive", {"kind": "cube", "name": "PierR", "size": 3, "location": [5, 0, 3]}),
        ("bl_create_primitive", {"kind": "cube", "name": "Lintel", "size": 3, "location": [0, 0, 7.5]}),
    ],
    "ring": [
        ("bl_create_primitive", {"kind": "plane", "name": "Floor", "size": 40}),
        ("bl_create_primitive", {"kind": "torus", "name": "Ring", "major_radius": 4.5,
                                  "minor_radius": 0.6, "location": [0, 0, 5], "rotation": [1.5708, 0, 0]}),
        ("bl_create_primitive", {"kind": "cylinder", "name": "Column", "radius": 1.4, "depth": 5,
                                  "location": [0, 0, 2.5]}),
    ],
    "stack": [
        ("bl_create_primitive", {"kind": "plane", "name": "Floor", "size": 40}),
        ("bl_create_primitive", {"kind": "cube", "name": "TowerA", "size": 2.2, "location": [-2.4, 0.6, 2.2]}),
        ("bl_create_primitive", {"kind": "cube", "name": "TowerB", "size": 1.8, "location": [1.2, -1.8, 1.8]}),
        ("bl_create_primitive", {"kind": "cylinder", "name": "Tank", "radius": 1.1, "depth": 3.2,
                                  "location": [2.6, 2.2, 1.6]}),
    ],
}


def port_open(port, timeout=0.4):
    s = socket.socket()
    s.settimeout(timeout)
    try:
        s.connect(("127.0.0.1", port))
        return True
    except OSError:
        return False
    finally:
        s.close()


def start_blender():
    env = dict(os.environ)
    ld = os.path.join(LD_ROOT, "usr", "lib", "x86_64-linux-gnu")
    if os.path.isdir(ld):
        env["LD_LIBRARY_PATH"] = ld + ":" + env.get("LD_LIBRARY_PATH", "")
    p = subprocess.Popen([BLENDER, "-b", "--python-expr", "import MifBlender; MifBlender.serve_forever()"],
                         stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, env=env)
    for _ in range(120):
        if port_open(PORT):
            return p
        if p.poll() is not None:
            raise RuntimeError("Blender exited before the bridge came up")
        time.sleep(0.5)
    p.terminate()
    raise RuntimeError("bridge did not open on port %d" % PORT)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--scene", default=None, help="gate|ring|stack (default: rotate by day)")
    ap.add_argument("--width", type=int, default=1080)
    ap.add_argument("--height", type=int, default=1920)
    ap.add_argument("--samples", type=int, default=24)
    a = ap.parse_args()

    import datetime as dt
    day = dt.date.today().toordinal()
    scene = a.scene or list(SCENES)[day % len(SCENES)]
    out = os.path.abspath(a.out)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    if os.path.exists(out):
        os.remove(out)

    started = None
    if not port_open(PORT):
        started = start_blender()

    import asyncio
    from mcp import ClientSession, StdioServerParameters
    from mcp.client.stdio import stdio_client

    dec = json.JSONDecoder()

    def parse(txt):
        try:
            return dec.raw_decode(txt.strip())[0]
        except Exception:
            return {"raw": txt[:400]}

    async def work():
        params = StdioServerParameters(command=os.path.join(os.path.dirname(PY), "mifblender-mcp"),
                                       args=[], env=None)
        async with stdio_client(params) as (r, w):
            async with ClientSession(r, w) as s:
                await s.initialize()
                calls = list(SCENES[scene]) + [
                    ("bl_create_material", {"name": "Concrete", "base_color": [0.62, 0.62, 0.60], "roughness": 0.85}),
                    ("bl_create_material", {"name": "Accent", "base_color": [0.78, 0.36, 0.12], "metallic": 0.6,
                                            "roughness": 0.35}),
                    ("bl_create_material", {"name": "Ground", "base_color": [0.10, 0.10, 0.11], "roughness": 0.95}),
                    ("bl_set_material_slots", {"object": "Floor", "slots": ["Ground"]}),
                    ("bl_create_light", {"type": "AREA", "name": "Key", "location": [7, -7, 9], "energy": 4000,
                                         "size": 9, "look_at": [0, 0, 2]}),
                    ("bl_create_light", {"type": "SUN", "name": "Rim", "location": [-5, 5, 7], "energy": 2.5,
                                         "look_at": [0, 0, 2]}),
                    ("bl_create_camera", {"name": "Cam", "location": [16, -16, 11], "look_at": [0.6, 0.6, 1.4],
                                          "lens": 34, "make_active": True}),
                    ("bl_set_render_settings", {"engine": "CYCLES", "resolution_x": a.width,
                                                "resolution_y": a.height, "samples": a.samples}),
                ]
                # paint whatever solid objects the scene made, by name
                for tool, args in SCENES[scene]:
                    nm = args.get("name")
                    if nm and args.get("kind") in ("cube", "cylinder", "torus"):
                        calls.append(("bl_set_material_slots",
                                      {"object": nm, "slots": ["Accent"] if nm in ("PierL", "PierR", "Ring", "Tank")
                                       else ["Concrete"]}))
                results, failed = [], []
                for tool, args in calls:
                    res = await s.call_tool("mif_call", {"tool": tool, "args": args})
                    d = parse(" ".join(getattr(c, "text", "") for c in res.content))
                    results.append((tool, bool(d.get("ok"))))
                    if not d.get("ok"):
                        failed.append({"tool": tool, "error": (d.get("error") or d.get("raw"))[:200]})
                res = await s.call_tool("mif_call", {"tool": "bl_render_still",
                                                     "args": {"file_path": out, "resolution_x": a.width,
                                                              "resolution_y": a.height, "samples": a.samples}})
                rj = parse(" ".join(getattr(c, "text", "") for c in res.content))
                return results, failed, rj

    try:
        results, failed, render = asyncio.run(work())
    finally:
        if started is not None:
            started.terminate()
            try:
                started.wait(timeout=10)
            except subprocess.TimeoutExpired:
                started.kill()

    size = os.path.getsize(out) if os.path.exists(out) else 0
    rec = {
        "out": out,
        "scene": scene,
        "size": [a.width, a.height],
        "samples": render.get("samples"),
        "engine": render.get("engine"),
        "render_seconds": render.get("elapsedSeconds"),
        "file_bytes": size,
        "wroteFile": bool(render.get("wroteFile")) and size > 0,
        "tool_calls": len(results),
        "tool_calls_ok": sum(1 for _, ok in results if ok),
        "failed": failed,
    }
    print("MifBlender plate: %s %dx%d scene=%s %dB in %.1fs (%d/%d calls ok)" % (
        out, a.width, a.height, scene, size, render.get("elapsedSeconds") or -1,
        rec["tool_calls_ok"], rec["tool_calls"], ))
    print(json.dumps(rec))
    return 0 if rec["wroteFile"] else 1


if __name__ == "__main__":
    sys.exit(main())
