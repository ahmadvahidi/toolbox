#!/usr/bin/env python3
"""Assemble a PoseMy.Art export folder into a reference pack + a labelled sheet.

Usage:
  python3 make_pack.py <export_dir> <out_dir> --slug seated-chair

The five files PoseMy.Art exports (Image, Depth, Canny, Normal, OpenPose) are
renamed to a stable set the image pipeline can address by name, plus a contact
sheet and a JSON manifest with the measured pixel size of every map.
"""
import argparse
import glob
import json
import os
import shutil

from PIL import Image, ImageDraw, ImageFont

KINDS = {
    "OpenPose": "openpose",
    "Depth": "depth",
    "Canny": "canny",
    "Normal": "normal",
    "": "image",  # plain PoseMy.Art-*.png, no kind in the name
}
ORDER = ["image", "openpose", "depth", "canny", "normal"]


def classify(name: str) -> str:
    stem = os.path.basename(name)
    for key, kind in KINDS.items():
        if key and f"-{key}-" in stem:
            return kind
    return "image"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("src")
    ap.add_argument("out")
    ap.add_argument("--slug", required=True)
    args = ap.parse_args()

    os.makedirs(args.out, exist_ok=True)
    got = {}
    for f in glob.glob(os.path.join(args.src, "*.png")):
        kind = classify(f)
        dst = os.path.join(args.out, f"{args.slug}-{kind}.png")
        shutil.copy2(f, dst)
        got[kind] = dst

    manifest = {"slug": args.slug, "source": "PoseMy.Art (posemy.art/app)", "maps": {}}
    for kind in ORDER:
        if kind in got:
            with Image.open(got[kind]) as im:
                manifest["maps"][kind] = {
                    "file": os.path.basename(got[kind]),
                    "size": list(im.size),
                    "mode": im.mode,
                    "bytes": os.path.getsize(got[kind]),
                }

    missing = [k for k in ORDER if k not in got]
    if missing:
        manifest["missing"] = missing

    # contact sheet: 5 panels, label bar per tile, 3 columns
    tiles = [(k, got[k]) for k in ORDER if k in got]
    if tiles:
        col = 3
        row = (len(tiles) + col - 1) // col
        cell, bar = 512, 34
        sheet = Image.new("RGB", (col * cell, row * (cell + bar)), (18, 18, 20))
        draw = ImageDraw.Draw(sheet)
        try:
            font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 22)
        except OSError:
            font = ImageFont.load_default()
        for i, (kind, path) in enumerate(tiles):
            x, y = (i % col) * cell, (i // col) * (cell + bar)
            with Image.open(path) as im:
                im = im.convert("RGBA")
                bg = Image.new("RGBA", im.size, (0, 0, 0, 255))
                sheet.paste(Image.alpha_composite(bg, im).convert("RGB").resize((cell, cell)), (x, y + bar))
            draw.text((x + 12, y + 6), kind.upper(), fill=(235, 235, 235), font=font)
        sheet_path = os.path.join(args.out, f"{args.slug}-sheet.png")
        sheet.save(sheet_path)
        manifest["sheet"] = os.path.basename(sheet_path)

    with open(os.path.join(args.out, f"{args.slug}.json"), "w") as fh:
        json.dump(manifest, fh, indent=2)
    print(json.dumps(manifest, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
