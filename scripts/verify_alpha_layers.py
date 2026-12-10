"""Verify real Alpha transparency vs fake checkerboard backgrounds in PNG outputs.

Inspired by Adrian Punk (@AdrianPunk115)'s Test 3 & Test 4 verification method:
checks whether AI-generated PNG layers and stickers truly contain Alpha=0
transparent pixels (instead of a solid baked gray-white checkerboard).

Usage:
    python scripts/verify_alpha_layers.py image1.png [image2.png ...]
    python scripts/verify_alpha_layers.py layer0.png layer1.png layer2.png --preview qa_checkerboard.jpg
"""

import argparse
import os
import sys
from PIL import Image, ImageDraw


def inspect_png(path, alpha_thresh=16):
    im = Image.open(path)
    w, h = im.size
    mode = im.mode
    total = w * h

    if "A" not in mode:
        return {
            "path": path,
            "size": (w, h),
            "mode": mode,
            "has_alpha": False,
            "pct_exact_zero": 0.0,
            "pct_near_zero": 0.0,
            "verdict": "FAIL (No Alpha channel — likely solid/fake checkerboard)",
        }

    rgba = im.convert("RGBA")
    alpha_band = rgba.getchannel("A")
    hist = alpha_band.histogram()  # 256 bins, fast in C inside Pillow!
    exact_zero = hist[0]
    near_zero = sum(hist[:alpha_thresh])

    pct_zero = (exact_zero / total) * 100.0
    pct_near = (near_zero / total) * 100.0

    if exact_zero == 0 and near_zero == 0:
        verdict = "OPAQUE (0% transparent — expected for Layer 0 base background, FAIL for stickers/cutouts)"
    else:
        verdict = f"TRUE ALPHA ({pct_zero:.1f}% alpha=0, {pct_near:.1f}% alpha<{alpha_thresh})"

    return {
        "path": path,
        "size": (w, h),
        "mode": mode,
        "has_alpha": True,
        "pct_exact_zero": pct_zero,
        "pct_near_zero": pct_near,
        "verdict": verdict,
    }


def make_checkerboard(w, h, cell=24):
    bg = Image.new("RGB", (w, h), (235, 235, 235))
    d = ImageDraw.Draw(bg)
    c1, c2 = (224, 224, 224), (246, 246, 246)
    for y in range(0, h, cell):
        for x in range(0, w, cell):
            col = c1 if ((x // cell) + (y // cell)) % 2 == 0 else c2
            d.rectangle([x, y, min(w, x + cell), min(h, y + cell)], fill=col)
    return bg


def build_preview(paths, results, out_path):
    tile_w, tile_h = 540, 720
    pad, top_h = 20, 64
    W = len(paths) * tile_w + (len(paths) + 1) * pad
    H = top_h + tile_h + pad + 40
    canvas = Image.new("RGB", (W, H), (28, 28, 30))
    draw = ImageDraw.Draw(canvas)
    draw.text((pad, 20), "Alpha Transparency & Layer Alignment Verification (True Checkerboard Test)", fill=(245, 245, 245))

    for i, (p, res) in enumerate(zip(paths, results)):
        x0 = pad + i * (tile_w + pad)
        y0 = top_h
        im = Image.open(p).convert("RGBA")
        im.thumbnail((tile_w, tile_h), Image.Resampling.LANCZOS)
        cb = make_checkerboard(im.width, im.height, cell=20).convert("RGBA")
        comp = Image.alpha_composite(cb, im).convert("RGB")
        px = x0 + (tile_w - comp.width) // 2
        py = y0 + (tile_h - comp.height) // 2
        canvas.paste(comp, (px, py))
        label = f"{os.path.basename(p)} | {res['size'][0]}x{res['size'][1]} | alpha<{16}: {res['pct_near_zero']:.1f}%"
        draw.text((x0, y0 + tile_h + 10), label, fill=(230, 210, 170))

    canvas.save(out_path, "JPEG", quality=92)
    print(f"Saved checkerboard verification sheet: {out_path}")


def main():
    parser = argparse.ArgumentParser(description="Verify real RGBA transparency in AI-generated PNGs.")
    parser.add_argument("images", nargs="+", help="PNG file path(s) to inspect")
    parser.add_argument("--thresh", type=int, default=16, help="Near-zero alpha threshold (default: 16)")
    parser.add_argument("--preview", help="Optional output JPEG path for checkerboard preview grid")
    args = parser.parse_args()

    results = []
    for p in args.images:
        if not os.path.isfile(p):
            print(f"ERROR: File not found: {p}", file=sys.stderr)
            sys.exit(1)
        res = inspect_png(p, alpha_thresh=args.thresh)
        results.append(res)
        print(
            f"{os.path.basename(res['path'])}: {res['size'][0]}x{res['size'][1]} "
            f"mode={res['mode']} | {res['verdict']}"
        )

    if args.preview:
        build_preview(args.images, results, args.preview)


if __name__ == "__main__":
    main()
