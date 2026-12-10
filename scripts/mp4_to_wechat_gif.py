"""Convert a short Google Flow Veo / Gemini MP4 animation into playable 1:1 & 9:16 GIF stickers.

Usage:
    python scripts/mp4_to_wechat_gif.py input.mp4 --out-1x1 images/test05_wechat_1x1.gif --out-9x16 images/test05_vertical_9x16.gif
"""

import argparse
import os
import subprocess
import tempfile


def make_palette_gif(src_mp4, out_gif, vf_scale, fps=12, max_colors=128):
    with tempfile.NamedTemporaryFile(suffix=".png", delete=False) as tf:
        pal_png = tf.name
    try:
        subprocess.run([
            "ffmpeg", "-y", "-v", "error",
            "-i", src_mp4,
            "-vf", f"fps={fps},{vf_scale},palettegen=max_colors={max_colors}:stats_mode=diff",
            pal_png
        ], check=True)
        subprocess.run([
            "ffmpeg", "-y", "-v", "error",
            "-i", src_mp4, "-i", pal_png,
            "-lavfi", f"fps={fps},{vf_scale}[x];[x][1:v]paletteuse=dither=bayer:bayer_scale=3",
            "-loop", "0",
            out_gif
        ], check=True)
    finally:
        if os.path.exists(pal_png):
            os.remove(pal_png)
    size_kb = os.path.getsize(out_gif) / 1024.0
    print(f"Saved {out_gif} ({size_kb:.1f} KB)")


def main():
    parser = argparse.ArgumentParser(description="Convert Flow/Veo MP4 into crisp 1:1 and 9:16 looping GIFs.")
    parser.add_argument("src_mp4", help="Input MP4 path")
    parser.add_argument("--out-1x1", required=True, help="Output 1:1 square GIF path (e.g., 400x400)")
    parser.add_argument("--out-9x16", required=True, help="Output 9:16 vertical GIF path (e.g., 360x640)")
    args = parser.parse_args()

    os.makedirs(os.path.dirname(os.path.abspath(args.out_1x1)), exist_ok=True)
    os.makedirs(os.path.dirname(os.path.abspath(args.out_9x16)), exist_ok=True)

    # 1:1 WeChat-ready square sticker (<= 500 KB target: 280x280, 8fps, 64 colors)
    # Note: crop center square around mascot + top header (y=0.05..0.85) or full upper square
    make_palette_gif(
        args.src_mp4,
        args.out_1x1,
        "crop=in_w:in_w:0:in_w*0.20,scale=280:280:flags=lanczos",
        fps=8,
        max_colors=64,
    )
    # 9:16 vertical sticker matching Gemini Web GIF proportion
    make_palette_gif(
        args.src_mp4,
        args.out_9x16,
        "scale=360:640:force_original_aspect_ratio=increase,crop=360:640,setsar=1",
        fps=10,
        max_colors=128,
    )


if __name__ == "__main__":
    main()
