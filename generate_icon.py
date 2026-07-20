#!/usr/bin/env python3
"""Generate PathCopy app icon with purple background and white copy-path symbol."""

import os
from PIL import Image, ImageDraw

SIZES = [16, 32, 64, 128, 256, 512, 1024]
ICONSET = "/Users/chenjunwen/Downloads/keyrun-main/PathCopy/Assets.xcassets/AppIcon.appiconset"


def rounded_rect(draw, xy, radius, fill):
    draw.rounded_rectangle(xy, radius=radius, fill=fill)


def draw_icon(size: int) -> Image.Image:
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    # Purple background (#7C3AED) with rounded corners
    pad = size // 16
    bg_radius = size // 8
    rounded_rect(draw, (pad, pad, size - pad, size - pad), bg_radius, "#7C3AED")

    # White document icon
    doc_w = int(size * 0.52)
    doc_h = int(size * 0.64)
    doc_x = (size - doc_w) // 2
    doc_y = (size - doc_h) // 2 - int(size * 0.02)
    doc_radius = size // 16
    rounded_rect(draw, (doc_x, doc_y, doc_x + doc_w, doc_y + doc_h), doc_radius, "white")

    # Folded corner
    fold = int(size * 0.16)
    corner_x = doc_x + doc_w - fold
    corner_y = doc_y
    draw.polygon(
        [
            (corner_x, doc_y),
            (doc_x + doc_w, doc_y),
            (doc_x + doc_w, doc_y + fold),
            (corner_x + int(fold * 0.25), doc_y + fold),
        ],
        fill="#D8B4FE",  # lighter purple for the fold
    )
    draw.line(
        [(corner_x, doc_y), (doc_x + doc_w, doc_y + fold)],
        fill="#7C3AED",
        width=max(1, size // 128),
    )

    # Document path lines
    line_w = int(doc_w * 0.62)
    line_h = int(size * 0.055)
    line_x = doc_x + (doc_w - line_w) // 2
    line_y = doc_y + int(doc_h * 0.34)
    gap = int(size * 0.10)
    rounded_rect(draw, (line_x, line_y, line_x + line_w, line_y + line_h), line_h // 2, "#7C3AED")
    rounded_rect(draw, (line_x, line_y + gap, line_x + line_w * 0.75, line_y + gap + line_h), line_h // 2, "#7C3AED")
    rounded_rect(draw, (line_x, line_y + gap * 2, line_x + line_w * 0.55, line_y + gap * 2 + line_h), line_h // 2, "#7C3AED")

    # Clipboard overlay at bottom-right
    clip_size = int(size * 0.32)
    clip_x = doc_x + doc_w - int(clip_size * 0.72)
    clip_y = doc_y + doc_h - int(clip_size * 0.72)
    clip_radius = size // 18
    rounded_rect(draw, (clip_x, clip_y, clip_x + clip_size, clip_y + clip_size), clip_radius, "white")
    # Clipboard clip
    clip_top_w = int(clip_size * 0.42)
    clip_top_h = int(clip_size * 0.12)
    clip_top_x = clip_x + (clip_size - clip_top_w) // 2
    clip_top_y = clip_y - clip_top_h // 2
    rounded_rect(draw, (clip_top_x, clip_top_y, clip_top_x + clip_top_w, clip_top_y + clip_top_h), clip_top_h // 2, "white")
    # Clipboard lines
    inner_pad = int(clip_size * 0.22)
    bar_w = clip_size - inner_pad * 2
    bar_h = int(size * 0.04)
    bar_x = clip_x + inner_pad
    bar_y = clip_y + int(clip_size * 0.40)
    rounded_rect(draw, (bar_x, bar_y, bar_x + bar_w, bar_y + bar_h), bar_h // 2, "#7C3AED")
    rounded_rect(draw, (bar_x, bar_y + int(size * 0.07), bar_x + bar_w * 0.7, bar_y + int(size * 0.07) + bar_h), bar_h // 2, "#7C3AED")

    return img


def main():
    os.makedirs(ICONSET, exist_ok=True)
    contents = {"images": [], "info": {"version": 1, "author": "xcode"}}

    for size in SIZES:
        for scale in [1, 2] if size < 512 else [1]:
            pixel = size * scale
            icon = draw_icon(pixel)
            filename = f"icon_{size}x{size}{'@2x' if scale == 2 else ''}.png"
            icon.save(os.path.join(ICONSET, filename), "PNG")
            contents["images"].append(
                {
                    "size": f"{size}x{size}",
                    "idiom": "mac",
                    "filename": filename,
                    "scale": f"{scale}x",
                }
            )

    # Also save a 1024 marketing icon
    draw_icon(1024).save("/Users/chenjunwen/Downloads/keyrun-main/PathCopy/icon_1024x1024.png", "PNG")

    with open(os.path.join(ICONSET, "Contents.json"), "w") as f:
        import json

        json.dump(contents, f, indent=2)

    print(f"Generated {len(contents['images'])} icons in {ICONSET}")


if __name__ == "__main__":
    main()
