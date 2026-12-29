#!/usr/bin/env python3
"""three_d_kit — real run for the 2026-12-29 3D-repos pack (trimesh + manifold3d).

Builds one parametric part (mounting bracket), booleans four bolt holes and a boss with
manifold3d (CSG), validates the mesh and exports STL + GLB.

    python tools/jobs/three_d_kit.py --out out/3d-kit
"""
import argparse
import json
import os
import time

import numpy as np
import trimesh


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="out/3d-kit")
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    t0 = time.time()

    # plate 60 x 40 x 8 mm
    plate = trimesh.creation.box(extents=[60, 40, 8])
    plate.apply_translation([0, 0, 4])

    # four M5 clearance holes (+-20, +-12)
    holes = []
    for sx in (-1, 1):
        for sy in (-1, 1):
            c = trimesh.creation.cylinder(radius=2.75, height=20, sections=64)
            c.apply_translation([sx * 20, sy * 12, 4])
            holes.append(c)

    # central boss 24 mm OD, 6 mm tall on top, plus a 10 mm bore through
    boss = trimesh.creation.cylinder(radius=12, height=6, sections=96)
    boss.apply_translation([0, 0, 8 + 2])
    bore = trimesh.creation.cylinder(radius=5, height=30, sections=96)
    bore.apply_translation([0, 0, 4])

    solid = trimesh.boolean.union([plate, boss], engine="manifold")
    cut = trimesh.boolean.difference([solid, *holes, bore], engine="manifold")
    cut.merge_vertices()

    vol_cm3 = float(cut.volume) / 1000.0
    info = {
        "engine": "manifold",
        "trimesh": trimesh.__version__,
        "watertight": bool(cut.is_watertight),
        "volume_mm3": round(float(cut.volume), 2),
        "volume_cm3": round(vol_cm3, 3),
        "area_mm2": round(float(cut.area), 2),
        "faces": int(len(cut.faces)),
        "vertices": int(len(cut.vertices)),
        "bodies": int(cut.body_count),
        "euler_number": int(cut.euler_number),
        "bounds_mm": np.round(cut.bounds, 2).tolist(),
        "pla_mass_g": round(vol_cm3 * 1.24, 2),
        "seconds": round(time.time() - t0, 2),
    }

    stl = os.path.join(a.out, "bracket.stl")
    glb = os.path.join(a.out, "bracket.glb")
    cut.export(stl)
    cut.export(glb)
    info["stl_bytes"] = os.path.getsize(stl)
    info["glb_bytes"] = os.path.getsize(glb)

    # reload the STL and re-validate (round trip)
    back = trimesh.load(stl)
    info["stl_reload_watertight"] = bool(back.is_watertight)
    info["stl_reload_volume_cm3"] = round(float(back.volume) / 1000.0, 3)

    with open(os.path.join(a.out, "report.json"), "w", encoding="utf-8") as f:
        json.dump(info, f, indent=1)
    print(json.dumps(info, indent=1))


if __name__ == "__main__":
    main()
