#!/usr/bin/env -S uv run --script
# /// script
# dependencies = ["pillow"]
# ///
"""Build the theme for one window size: uv run tools/build.py 1728x998

Chrome places theme images from the window's top-left corner and cannot anchor
them to the right or bottom, so the Grail and the beast are positioned here.
"""
import re
import shutil
import sys
from pathlib import Path

from PIL import Image, ImageChops

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "theme"
TOP = 16  # Chrome starts drawing theme images 16px down (kFrameHeightAboveTabs)
GRAIL_X = 1681  # the Grail's centre in theme/toolbar.png
GRAIL_FROM_RIGHT = 47  # where its centre goes, measured from the window's right edge
BEAST_HEIGHT = 300  # theme/frame.png is plain above its last 300px

match = re.fullmatch(r"(\d+)x(\d+)", sys.argv[1]) if len(sys.argv) == 2 else None
if not match:
    sys.exit("usage: uv run tools/build.py WIDTHxHEIGHT (the window size, e.g. 1728x998)")
width, height = map(int, match.groups())
if width < 500 or height < BEAST_HEIGHT:
    sys.exit(f"the window must be at least 500x{BEAST_HEIGHT}")

# The artwork is 2x, so positions are doubled. The clouds tile, so shifting them wraps cleanly.
toolbar = Image.open(SRC / "toolbar.png").convert("RGB")
toolbar = ImageChops.offset(toolbar, 2 * (width - GRAIL_FROM_RIGHT - GRAIL_X), 0)

art = Image.open(SRC / "frame.png").convert("RGB")
frame = Image.new("RGB", (art.width, 2 * (height + TOP)), art.getpixel((0, 0)))
beast = art.crop((0, art.height - 2 * BEAST_HEIGHT, art.width, art.height))
frame.paste(beast, (0, frame.height - beast.height))

out = ROOT / "themes" / f"{width}x{height}"
(out / "images").mkdir(parents=True, exist_ok=True)
for name, image in {"toolbar": toolbar, "frame": frame}.items():
    image.save(out / "images" / f"{name}2x.png", optimize=True)
    half = image.resize((image.width // 2, image.height // 2), Image.Resampling.LANCZOS)
    half.save(out / "images" / f"{name}1x.png", optimize=True)
shutil.copy(SRC / "sunset.png", out / "images" / "sunset.png")
shutil.copy(SRC / "manifest.json", out / "manifest.json")
print(f"Built {out.relative_to(ROOT)}")
