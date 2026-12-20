#!/usr/bin/env -S uv run --script
# /// script
# dependencies = ["pillow"]
# ///
"""Build the theme for one window size: uv run tools/build.py 1728x998

Joins the separate artwork in art/parts/ into the three images Chrome needs, and
writes art/mockups/<size>.jpeg: the artwork as it sits in the window, without
Chrome's own buttons, tabs and search box.

Chrome places theme images from the window's top-left corner and cannot anchor
them to the right or bottom, so the Grail and the beast are positioned here.
"""
import json
import re
import shutil
import sys
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parent.parent
ART = ROOT / "art"
PARTS = ART / "parts"
LANCZOS = Image.Resampling.LANCZOS

TOP = 16  # Chrome starts drawing theme images 16px down (kFrameHeightAboveTabs)
SIDEBAR, CHROME_TOP = 240, 81  # vertical tabs and toolbar + bookmarks bar, in CSS px
COLORS = json.loads((ROOT / "theme" / "manifest.json").read_text())["theme"]["colors"]
FRAME_COLOR, PAGE_COLOR = tuple(COLORS["frame"]), tuple(COLORS["ntp_background"])

# New tab page. Positions are in a 2560x1536 scene (bg-sunset-castle.jpeg, which
# already holds the castle, sun, clouds, trees and robed figure), shown
# as 1600x960 CSS px for a 1728x998 window and scaled for others. Each row: part, x, y and width of
# its visible pixels, rotation in degrees, mirrored. Measured by matching each
# part against a hand-made mockup, the "reference" below; drawn in this order.
SCENE_SIZE = (2560, 1536)
PAGE_TOP = 38  # CSS px, less than CHROME_TOP so the scene still covers the page without the bookmarks bar
TITLE_SECOND_LINE = 640  # in title-logo.png, "and the Holy Grail" starts below this row
INK = (24, 18, 12)  # the reference mockup prints that line in black
SCENE = [
    ("char-french-taunter", 708.3, 885.0, 155.3, 0, False),
    ("prop-castle", 305, 412, 576, 0, False),  # the castle again, over the taunter, to hide his cut-out
    ("prop-dirt-trail", 875, 958, 917.5, 0, False),  # placed by eye: the reference draws a different trail
    ("prop-giant-foot", -13.5, -196.2, 729.0, 32, True),
    ("title-logo", 1033.4, 66.9, 483.6, 0, False),
    ("char-god-in-clouds", 1767.6, -3.5, 655.5, 0, False),
    ("char-killer-rabbit", 1804.9, 838.4, 457.7, 0, False),
    ("prop-holy-hand-grenade", 1420.7, 978.2, 191.6, 0, False),
    ("char-arthur-and-patsy", 995.1, 1023.7, 415.2, 0, False),
    ("char-knights-group", 1430.1, 1105.5, 652.4, 0, False),
    ("char-black-knight", 2208.8, 958.5, 194.7, 0, False),
]

# Sidebar, in 2x px. The beast stands on the cave floor, between the walls.
FRAME_WIDTH = 480
BEAST_X, BEAST_WIDTH, BEAST_FEET_FROM_BOTTOM = 96, 300, 4
WALL_CANVAS_WIDTH, CAVE_ASPECT = 1536, 2558 / 1536  # the canvas the two wall cut-outs were drawn on
APOLOGY_WIDTH, APOLOGY_ABOVE_CAVE = 410, 45  # the text's width, and the gap between it and the cave
CAVE_CUT = 230  # rows cut off the top of the walls, to make the cave shorter without scaling it
CAVE_FADE = 160  # rows over which the top of the cave fades to black

# The credits behind the tabs, close together to leave the top of the sidebar black for the tabs.
# Each row: text, its centre from the sidebar's left and from the window's top in CSS px, italic.
FONTS = ART / "fonts"  # Liberation Sans, which has Arial's letter widths
CREDIT_SIZE, CREDIT_COLOR = 18, (92, 90, 86)  # 2x px
CREDIT_GAP = 30  # CSS px between two credits; lines closer than this belong together
CREDITS = [
    ("Directed by", 144, 22.5, True),
    ("40 SPECIALLY TRAINED", 120, 341.5, False),
    ("ECUADORIAN MOUNTAIN LLAMAS", 120, 353, False),
    ("6 VENEZUELAN RED LLAMAS", 120, 383, False),
    ("142 MEXICAN WHOOPING LLAMAS", 120, 413, False),
    ("14 NORTH CHILEAN GUANACOS", 120, 443, False),
    ("(CLOSELY RELATED TO THE LLAMA)", 120, 455.5, False),
    ("REG LLAMA OF BRIXTON", 120, 485.5, False),
    ("76000 BATTERY LLAMAS", 120, 515.5, False),
    ("FROM 'LLAMA-FRESH' FARMS LTD.", 120, 529.5, False),
    ("NEAR PARAGUAY", 120, 541, False),
    ("and", 120, 571, True),
    ("TERRY GILLIAM & TERRY JONES", 120, 593, False),
]

# Toolbar, in 2x px. The Grail's place and size were measured in the reference mockup.
TOOLBAR_HEIGHT = 322
GRAIL_IN_ART = (2944, 590)  # the centre of the glowing ring in grail-clouds.jpeg
GRAIL_SCALE = 0.39
GRAIL_Y = 110  # that centre, from the top of the toolbar image
GRAIL_FROM_RIGHT = 50  # CSS px from the window width to that centre, in the toolbar image
CLOUDS_ONLY = 2400  # grail-clouds.jpeg has only clouds left of this column
TINT = (0.541, 0.597, 0.596)  # darkens the clouds so the white toolbar text stays readable
GLOW_INNER, GLOW_OUTER = 125, 185  # full brightness inside, fully tinted outside

# Only for the mockup image: where Chrome draws the toolbar image, in CSS px.
# Measured by matching the previous toolbar image against the reference mockup.
TOOLBAR_ORIGIN = (-20, -TOP)
MOCKUP_SCALE = 2670 / 1728  # the reference mockup's pixels per CSS px


def visible(name):
    """A part cut down to its visible pixels."""
    image = Image.open(PARTS / f"{name}.png").convert("RGBA")
    return image.crop(image.getchannel("A").point(lambda v: 255 if v > 8 else 0).getbbox())


def build_scene(factor):
    """The new tab page scene, at `factor` output px per scene px."""
    size = [round(v * factor) for v in SCENE_SIZE]
    scene = Image.open(PARTS / "bg-sunset-castle.jpeg").convert("RGBA").resize(size, LANCZOS)
    for name, x, y, width, angle, mirrored in SCENE:
        part = visible(name)
        if name == "title-logo":
            ink = Image.new("RGBA", (part.width, part.height - TITLE_SECOND_LINE), INK)
            ink.putalpha(part.getchannel("A").crop((0, TITLE_SECOND_LINE, *part.size)))
            part.paste(ink, (0, TITLE_SECOND_LINE))
        if mirrored:
            part = ImageOps.mirror(part)
        if angle:
            part = part.rotate(angle, expand=True, resample=Image.Resampling.BICUBIC)
        scale = width * factor / part.width
        part = part.resize((round(part.width * scale), round(part.height * scale)), LANCZOS)
        layer = Image.new("RGBA", scene.size)
        layer.paste(part, (round(x * factor), round(y * factor)))  # paste clips parts that hang off the edge
        scene.alpha_composite(layer)
    return scene.convert("RGB")


def build_frame(height):
    """The sidebar: black, the credits, the apology, and the beast in its cave."""
    frame = Image.new("RGBA", (FRAME_WIDTH, 2 * (height + TOP)), FRAME_COLOR + (255,))
    # The walls were drawn on a canvas CAVE_ASPECT times as tall as it is wide, in its top corners.
    cave_top = frame.height - round(FRAME_WIDTH * CAVE_ASPECT)
    for side in ("left", "right"):
        wall = visible(f"cave-wall-{side}-cutout")
        scale = FRAME_WIDTH / WALL_CANVAS_WIDTH
        wall = wall.resize((round(wall.width * scale), round(wall.height * scale)), LANCZOS)
        wall = wall.crop((0, CAVE_CUT, wall.width, wall.height))
        fade = Image.new("L", wall.size, 255)
        fade.paste(Image.linear_gradient("L").resize((wall.width, CAVE_FADE)), (0, 0))
        wall.putalpha(ImageChops.multiply(wall.getchannel("A"), fade))
        frame.alpha_composite(wall, (0 if side == "left" else FRAME_WIDTH - wall.width, cave_top + CAVE_CUT))
    floor = visible("cave-floor-rubble")
    floor = floor.resize((FRAME_WIDTH, round(floor.height * FRAME_WIDTH / floor.width)), LANCZOS)
    frame.alpha_composite(floor, (0, frame.height - floor.height))
    beast = visible("char-black-beast-shadow")
    beast = beast.resize((BEAST_WIDTH, round(beast.height * BEAST_WIDTH / beast.width)), LANCZOS)
    frame.alpha_composite(beast, (BEAST_X, frame.height - BEAST_FEET_FROM_BOTTOM - beast.height))
    card = Image.open(PARTS / "card-apology.jpeg").convert("RGB")
    text = card.crop(card.convert("L").point(lambda v: 255 if v > 128 else 0).getbbox())  # just the lettering
    text = text.resize((APOLOGY_WIDTH, round(text.height * APOLOGY_WIDTH / text.width)), LANCZOS)
    apology_top = cave_top + CAVE_CUT - APOLOGY_ABOVE_CAVE - text.height
    frame.paste(text, ((FRAME_WIDTH - text.width) // 2, apology_top))
    # In a short window, leave out the credits that would reach the apology, each one whole.
    count = sum(2 * (TOP + y + CREDIT_GAP) <= apology_top for _, _, y, _ in CREDITS)
    while 0 < count < len(CREDITS) and CREDITS[count][2] - CREDITS[count - 1][2] < CREDIT_GAP:
        count -= 1
    draw = ImageDraw.Draw(frame)
    for line, x, y, italic in CREDITS[:count]:
        file = FONTS / ("LiberationSans-BoldItalic.ttf" if italic else "LiberationSans-Bold.ttf")
        # Pillow's own layout: the other one needs a system library and spaces letters differently.
        font = ImageFont.truetype(file, CREDIT_SIZE, layout_engine=ImageFont.Layout.BASIC)
        at = (2 * x, 2 * (TOP + y))
        assert draw.textbbox(at, line, font=font, anchor="mm")[3] < apology_top, f"{line!r} runs into the apology"
        draw.text(at, line, font=font, fill=CREDIT_COLOR, anchor="mm")
    return frame.convert("RGB")


def build_toolbar(width):
    """Clouds across the toolbar with the Grail near the window's right edge."""
    art = Image.open(PARTS / "grail-clouds.jpeg").convert("RGB")
    art = art.resize((round(art.width * GRAIL_SCALE), round(art.height * GRAIL_SCALE)), LANCZOS)
    grail_x = 2 * (width - GRAIL_FROM_RIGHT)
    left = grail_x - round(GRAIL_IN_ART[0] * GRAIL_SCALE)
    top = GRAIL_Y - round(GRAIL_IN_ART[1] * GRAIL_SCALE)
    toolbar = Image.new("RGB", (max(5600, 2 * width + 200), TOOLBAR_HEIGHT))
    # The art does not tile, so fill the rest with its cloud-only part, mirrored every other time.
    clouds = art.crop((0, 0, round(CLOUDS_ONLY * GRAIL_SCALE), art.height))
    tiles = [ImageOps.mirror(clouds), clouds]
    x, i = left, 0
    while x > 0:
        x -= clouds.width
        toolbar.paste(tiles[i % 2], (x, top))
        i += 1
    x, i = left + art.width, 0
    while x < toolbar.width:
        toolbar.paste(tiles[i % 2], (x, top))
        x += clouds.width
        i += 1
    toolbar.paste(art, (left, top))
    # Tint everything except a soft disc around the Grail.
    dark = Image.merge("RGB", [band.point(lambda v, t=t: round(v * t)) for band, t in zip(toolbar.split(), TINT)])
    glow = Image.new("L", toolbar.size, 0)
    ImageDraw.Draw(glow).ellipse(
        [grail_x - GLOW_OUTER, GRAIL_Y - GLOW_OUTER, grail_x + GLOW_OUTER, GRAIL_Y + GLOW_OUTER], fill=255
    )
    glow = glow.filter(ImageFilter.GaussianBlur((GLOW_OUTER - GLOW_INNER) / 2))
    return Image.composite(toolbar, dark, glow)


def build_mockup(width, height, frame, toolbar, scene):
    """The artwork placed as Chrome places it, at 2x, then scaled like the reference mockup."""
    window = Image.new("RGB", (2 * width, 2 * height), FRAME_COLOR)
    window.paste(frame, (0, window.height - frame.height))
    view = (2 * (width - SIDEBAR), 2 * (height - CHROME_TOP))
    page = Image.new("RGB", view, PAGE_COLOR)
    assert scene.width >= view[0] and scene.height >= view[1], "the scene does not cover the new tab page"
    page.paste(scene, ((view[0] - scene.width) // 2, (view[1] - scene.height) // 2))  # centred, like Chrome
    window.paste(page, (2 * SIDEBAR, 2 * CHROME_TOP))
    strip = Image.new("RGB", (2 * (width - SIDEBAR), 2 * CHROME_TOP))
    strip.paste(toolbar, (2 * (TOOLBAR_ORIGIN[0] - SIDEBAR), 2 * TOOLBAR_ORIGIN[1]))
    window.paste(strip, (2 * SIDEBAR, 0))
    return window.resize((round(width * MOCKUP_SCALE), round(height * MOCKUP_SCALE)), LANCZOS)


match = re.fullmatch(r"(\d+)x(\d+)", sys.argv[1]) if len(sys.argv) == 2 else None
if not match:
    sys.exit("usage: uv run tools/build.py WIDTHxHEIGHT (the window size, e.g. 1728x998)")
width, height = map(int, match.groups())
if width < 500 or height < 300:
    sys.exit("the window must be at least 500x300")

# Chrome fills unselected tabs with a misplaced piece of the frame image unless the theme
# gives them their own image; alpha is not allowed there, so plain black is the nearest to none.
tab = Image.new("RGB", (16, 16), FRAME_COLOR)
# The scene's CSS px per scene px: just enough to cover the new tab page. Chrome centres it.
scene_scale = max((width - SIDEBAR) / SCENE_SIZE[0], (height - PAGE_TOP) / SCENE_SIZE[1])
images = {
    "frame": build_frame(height),
    "toolbar": build_toolbar(width),
    "sunset": build_scene(2 * scene_scale),
}

out = ROOT / "themes" / f"{width}x{height}"
(out / "images").mkdir(parents=True, exist_ok=True)
for name, image in images.items():
    image.save(out / "images" / f"{name}2x.png", optimize=True)
    half = image.resize((image.width // 2, image.height // 2), LANCZOS)
    half.save(out / "images" / f"{name}1x.png", optimize=True)
tab.save(out / "images" / "tab.png")
shutil.copy(ROOT / "theme" / "manifest.json", out / "manifest.json")
mockup = ART / "mockups" / f"{width}x{height}.jpeg"
mockup.parent.mkdir(exist_ok=True)
build_mockup(width, height, *images.values()).save(mockup, quality=92)
print(f"Built {out.relative_to(ROOT)} and {mockup.relative_to(ROOT)}")
