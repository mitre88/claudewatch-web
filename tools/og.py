#!/usr/bin/env python3
"""Draws the share images (img/og/*.jpg) and the site icons. Needs Pillow and macOS fonts.

Run after adding or renaming a page:  python3 tools/og.py <path to AppIcon-1024.png>
"""
import re
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

import build

S, W, H = 2, 1200, 630
OUT = build.ROOT / "img" / "og"
INK, PANEL, TEXT, MUTED, ACCENT = "#131416", "#201d1c", "#f6f2ec", "#c9bdb2", "#f5ab77"


def font(size, weight=700, mono=False):
    face = ImageFont.truetype("/System/Library/Fonts/SFNSMono.ttf" if mono else "/System/Library/Fonts/SFNS.ttf", size * S)
    axes = face.get_variation_axes()
    wanted = {b"Weight": weight, b"Optical Size": min(96, max(17, size)), b"Width": 100, b"GRAD": 400}
    face.set_variation_by_axes([min(a["maximum"], max(a["minimum"], wanted.get(a["name"], a["default"]))) for a in axes])
    return face


def copper():
    """The same stage the landing uses: a warm light at the top right with a dot grid."""
    small = Image.new("RGB", (W // 4, H // 4))
    stops = [(0.0, (239, 171, 125)), (0.5, (189, 106, 58)), (1.0, (105, 54, 24))]
    cx, cy, rx, ry = W * .78 / 4, H * .2 / 4, W * 1.05 / 4, H * 1.15 / 4
    for y in range(small.height):
        for x in range(small.width):
            d = min(1, (((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2) ** .5)
            (a, ca), (b, cb) = (stops[0], stops[1]) if d < .5 else (stops[1], stops[2])
            k = (d - a) / (b - a)
            small.putpixel((x, y), tuple(round(p + (q - p) * k) for p, q in zip(ca, cb)))
    stage = small.resize((W * S, H * S), Image.BICUBIC).convert("RGBA")
    dots = Image.new("RGBA", stage.size)
    draw = ImageDraw.Draw(dots)
    for y in range(8 * S, H * S, 16 * S):
        for x in range(7 * S, W * S, 16 * S):
            draw.ellipse((x - 2, y - 2, x + 2, y + 2), fill=(68, 30, 17, 60))
    return Image.alpha_composite(stage, dots)


STAGE = copper()


def rounded(size, radius):
    mask = Image.new("L", size)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, size[0] - 1, size[1] - 1), radius, fill=255)
    return mask


def wrap(draw, text, face, width):
    lines, line = [], ""
    for word in text.split():
        trial = f"{line} {word}".strip()
        if draw.textlength(trial, font=face) > width and line:
            lines.append(line)
            line = word
        else:
            line = trial
    return lines + [line]


def card(name, label, title, shot="preview-home"):
    canvas = STAGE.copy()
    box = (56 * S, 64 * S, 842 * S, 566 * S)
    shadow = Image.new("RGBA", canvas.size)
    ImageDraw.Draw(shadow).rounded_rectangle((box[0], box[1] + 18 * S, box[2], box[3] + 18 * S), 26 * S, fill=(40, 14, 4, 150))
    canvas = Image.alpha_composite(canvas, shadow.filter(ImageFilter.GaussianBlur(22 * S)))
    draw = ImageDraw.Draw(canvas)
    draw.rounded_rectangle(box, 26 * S, fill=PANEL)
    draw.line((box[0], 122 * S, box[2], 122 * S), fill="#49413b", width=S)
    for i, color in enumerate(("#db8a65", "#a48f7d", "#a48f7d")):
        draw.ellipse(((86 + i * 24) * S, 86 * S, (100 + i * 24) * S, 100 * S), fill=color)
    draw.text((170 * S, 93 * S), label, font=font(22, 600, True), fill=MUTED, anchor="lm")

    for size in (66, 60, 54, 50, 46):  # three lines at most, so no word is left alone
        face = font(size, 760)
        lines = wrap(draw, title, face, 660 * S)
        if len(lines) <= 3:
            break
    y = 164 * S
    for line in lines:
        draw.text((96 * S, y), line, font=face, fill=TEXT)
        y += round(size * 1.12 * S)
    draw.rounded_rectangle((96 * S, 488 * S, 136 * S, 528 * S), 10 * S, fill="#3a2a1f")
    draw.text((116 * S, 507 * S), "[cw]", font=font(15, 650, True), fill=ACCENT, anchor="mm")
    draw.text((150 * S, 508 * S), "ClaudeWatch", font=font(25, 700), fill=TEXT, anchor="lm")
    draw.text((box[2] - 34 * S, 508 * S), "claudemonitor.app", font=font(20, 500), fill=MUTED, anchor="rm")

    phone = Image.open(build.ROOT / "img" / f"{shot}.webp").convert("RGB")
    width = 272 * S
    phone = phone.resize((width, round(width * phone.height / phone.width)), Image.LANCZOS)
    frame = Image.new("RGBA", (width + 14 * S, phone.height + 14 * S))
    frame.paste("#272220", (0, 0), rounded(frame.size, 46 * S))
    frame.paste(phone, (7 * S, 7 * S), rounded(phone.size, 40 * S))
    drop = Image.new("RGBA", canvas.size)
    at = (872 * S, 98 * S)
    ImageDraw.Draw(drop).rounded_rectangle((at[0], at[1] + 12 * S, at[0] + frame.width, at[1] + frame.height), 46 * S, fill=(40, 14, 4, 170))
    canvas = Image.alpha_composite(canvas, drop.filter(ImageFilter.GaussianBlur(18 * S)))
    canvas.alpha_composite(frame, at) if at[1] + frame.height <= canvas.height else canvas.paste(frame, at, frame)
    OUT.mkdir(parents=True, exist_ok=True)
    canvas.convert("RGB").resize((W, H), Image.LANCZOS).save(OUT / f"{name}.jpg", quality=86, optimize=True, progressive=True)


def icons(source):
    art, img = Image.open(source).convert("RGB"), build.ROOT / "img"
    for size, name in ((512, "icon-512.png"), (192, "icon-192.png"), (180, "apple-touch-icon.png")):
        art.resize((size, size), Image.LANCZOS).save(img / name, optimize=True)
    close = art.crop((150, 150, 874, 874))  # the mascot alone stays readable at 32 px
    close.save(build.ROOT / "favicon.ico", sizes=[(16, 16), (32, 32), (48, 48)])


def main():
    home = {"en": "Your Claude Code sessions, on your iPhone.", "es": "Tus sesiones de Claude Code, en tu iPhone.", "fr": "Vos sessions Claude Code, sur votre iPhone."}
    for lang, title in home.items():
        card(f"{lang}-home", "Mac + iPhone", title)
    for lang in ("en", "es"):
        t = build.T[lang]
        card(f"{lang}-hub", t["guides"], t["hub_h1"])
        card(f"{lang}-news", t["news"], t["news_h1"], "preview-sessions")
        for key, page in build.PAGES[lang].items():
            shot = {"waiting": "preview-home", "remote": "preview-remote", "permissions": "preview-remote", "parallel": "preview-sessions", "prompts": "preview-remote", "stuck": "preview-sessions",
                    "tips": "preview-remote", "uses": "preview-sessions"}.get(key, "preview-home")
            card(f"{lang}-{key}", page["topic"], re.sub(r"[`*]", "", page["title"]), shot)
    if len(sys.argv) > 1:
        icons(sys.argv[1])
    print(len(list(OUT.glob("*.jpg"))), "share images")


if __name__ == "__main__":
    main()
