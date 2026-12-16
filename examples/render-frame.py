"""Render one deterministic title-card frame with Pillow (PIL) — PASS.

Part of the tested stack (see ../tested-repos.md): Pillow for stills,
ffmpeg 8.1.2 for assembly. Render every frame the same way, then:

    ffmpeg -framerate 30 -i frames/frame_%04d.png -c:v libx264 -pix_fmt yuv420p out.mp4

Usage:
    pip install pillow
    python render-frame.py            # writes frame_0000.png (1280x720)
    python render-frame.py --frames 90  # writes a 3s sequence at 30fps
"""

import argparse
import math
import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1280, 720
GOLD = (212, 175, 106)
WHITE = (244, 241, 232)


def ease_out_cubic(t: float) -> float:
    return 1 - (1 - t) ** 3


def load_font(size: int) -> ImageFont.FreeTypeFont:
    for path in (
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "C:/Windows/Fonts/arialbd.ttf",
        "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
    ):
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def render_frame(index: int, total: int) -> Image.Image:
    """One frame of a title reveal with a gold accent bar and glow dot."""
    t = index / max(total - 1, 1)          # 0..1 across the clip
    reveal = ease_out_cubic(min(t / 0.35, 1))  # title lands in first 35%

    img = Image.new("RGB", (W, H), (10, 10, 16))
    draw = ImageDraw.Draw(img, "RGBA")

    # Soft gold glow, top right (deterministic, no randomness)
    for r in range(320, 0, -16):
        alpha = int(26 * (1 - r / 320))
        draw.ellipse([W - 220 - r, -160 - r, W - 220 + r, -160 + r],
                     fill=GOLD + (alpha,))

    # Accent bar grows with the reveal
    bar_w = int(140 * reveal)
    draw.rectangle([90, 210, 90 + bar_w, 226], fill=GOLD)

    # Title rises and fades in
    title = "DARK LUXURY"
    font = load_font(118)
    y = int(260 + (1 - reveal) * 60)
    draw.text((88, y), title, font=font,
              fill=WHITE + (int(255 * reveal),))

    sub = "Websites people remember"
    draw.text((92, y + 150), sub, font=load_font(44),
              fill=(170, 166, 186, int(255 * reveal)))

    # Progress dots along the bottom
    for i in range(5):
        cx = 100 + i * 44
        filled = t >= (i + 1) / 5
        draw.ellipse([cx, H - 70, cx + 18, H - 52],
                     fill=GOLD if filled else (70, 70, 90))
    return img


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--frames", type=int, default=1)
    parser.add_argument("--out", default="frames")
    args = parser.parse_args()

    os.makedirs(args.out, exist_ok=True)
    for i in range(args.frames):
        path = os.path.join(args.out, f"frame_{i:04d}.png")
        render_frame(i, args.frames).save(path)
    print(f"Wrote {args.frames} frame(s) to {args.out}/ at {W}x{H}")
    print("Assemble: ffmpeg -framerate 30 -i "
          f"{args.out}/frame_%04d.png -c:v libx264 -pix_fmt yuv420p out.mp4")


if __name__ == "__main__":
    main()
