#!/usr/bin/env python3
"""Render THE WORLD TODAY front page for Sunday 6 December 2026.

Everything is fixed: same layout, same wording, same fonts on every run,
so the PNG bytes are reproducible. No clock, no network, no randomness.
Writes entry.png (1024x1024, under 1 MiB) next to this file.
"""

import os

from PIL import Image, ImageDraw, ImageFont

PAGE = 1024
SIDE = 42
GUTTER = 30
BLACK = (15, 15, 15)
CRIMSON = (172, 28, 28)
SLATE = (105, 105, 105)
RULE = (210, 210, 210)
PANEL = (245, 243, 238)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def load(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


class Page:
    def __init__(self):
        self.image = Image.new("RGB", (PAGE, PAGE), "white")
        self.pen = ImageDraw.Draw(self.image)
        self.cache = {}

    def typeface(self, name, size):
        key = (name, size)
        if key not in self.cache:
            self.cache[key] = load(name, size)
        return self.cache[key]

    def text_width(self, text, name, size):
        return self.pen.textlength(text, font=self.typeface(name, size))

    def wrapped(self, text, name, size, max_width):
        """Split text into lines that fit max_width pixels."""
        out = []
        for chunk in text.split("\n"):
            words = chunk.split()
            line = ""
            for word in words:
                candidate = f"{line} {word}".strip()
                if self.text_width(candidate, name, size) <= max_width:
                    line = candidate
                else:
                    if line:
                        out.append(line)
                    line = word
            if line:
                out.append(line)
        return out

    def paragraph(self, x, y, text, name, size, max_width, leading, colour=BLACK):
        face = self.typeface(name, size)
        for row in self.wrapped(text, name, size, max_width):
            self.pen.text((x, y), row, font=face, fill=colour)
            y += leading
        return y

    def centred(self, y, text, name, size, colour=BLACK):
        face = self.typeface(name, size)
        width = self.pen.textlength(text, font=face)
        self.pen.text(((PAGE - width) / 2, y), text, font=face, fill=colour)
        return y + size + 6

    def rule(self, y, weight=2, colour=BLACK):
        self.pen.line([(SIDE, y), (PAGE - SIDE, y)], fill=colour, width=weight)
        return y + weight

    def story(self, x, y, width, tag, title, summary):
        self.pen.text((x, y), tag, font=self.typeface("DejaVuSans-Bold.ttf", 14),
                      fill=CRIMSON)
        y += 22
        y = self.paragraph(x, y, title, "DejaVuSerif-Bold.ttf", 23,
                           width, 29)
        y += 3
        y = self.paragraph(x, y, summary, "DejaVuSans.ttf", 15,
                           width, 21)
        return y


def build():
    page = Page()
    pen = page.pen
    col = (PAGE - 2 * SIDE - GUTTER) // 2

    # Masthead
    page.centred(16, "THE WORLD TODAY", "DejaVuSerif-Bold.ttf", 72)
    y = page.rule(102, 3)
    y = page.rule(y + 5, 1)
    dateline = "SUNDAY 6 DECEMBER 2026   |   ONE IMAGE, THE WHOLE WORLD"
    dl_w = page.text_width(dateline, "DejaVuSans-Bold.ttf", 19)
    pen.text(((PAGE - dl_w) / 2, y + 8), dateline,
             font=page.typeface("DejaVuSans-Bold.ttf", 19), fill=CRIMSON)

    # Lead story inside a tinted panel
    y += 46
    panel_top = y
    pen.rectangle([SIDE, y, PAGE - SIDE, y + 208], fill=PANEL)
    pen.text((SIDE + 22, y + 14), "LEAD STORY",
             font=page.typeface("DejaVuSans-Bold.ttf", 15), fill=CRIMSON)
    y = page.paragraph(SIDE + 22, y + 40,
                       "Tunnel fire on Fujian expressway kills 26",
                       "DejaVuSerif-Bold.ttf", 38, PAGE - 2 * SIDE - 44, 46)
    y = page.paragraph(SIDE + 22, y + 6,
                       "A truck catches fire inside the Jikeng tunnel on the "
                       "Shenyang-Haikou expressway late on Friday night; "
                       "rescuers pull dozens from the smoke-filled bore.",
                       "DejaVuSans.ttf", 17, PAGE - 2 * SIDE - 44, 23)
    y = panel_top + 224
    y = page.rule(y, 2)
    y += 18

    # Two columns of stories
    left_y = page.story(SIDE, y, col, "PAKISTAN",
                        "Attack on Barrick gold mine in Balochistan kills 8",
                        "Gunmen storm the mine site; among the dead are "
                        "Australian and South African nationals.")
    left_y += 20
    left_y = page.story(SIDE, left_y, col, "GULF",
                        "US F-16 down near Strait of Hormuz; pilot rescued",
                        "The jet goes down in the strait and its pilot is "
                        "picked up by an unmanned boat.")
    left_y += 20
    left_y = page.story(SIDE, left_y, col, "RED SEA",
                        "Houthi missile hits Farasan Port pier; tanker struck off UAE",
                        "A ballistic missile hits the Saudi Red Sea pier and "
                        "a projectile strikes a tanker east of Dibba; the "
                        "Saudi-led coalition vows a response.")

    right_y = page.story(SIDE + col + GUTTER, y, col, "DOHA",
                         "Doha Forum ends in stalemate on US-Iran war",
                         "Qatar's prime minister says talks on ending the "
                         "war made no breakthrough at the 2026 forum.")
    right_y += 20
    right_y = page.story(SIDE + col + GUTTER, right_y, col, "UKRAINE",
                         "MI6 chief: 600,000+ Russian troops killed",
                         "Britain's spy chief puts Russian battlefield deaths "
                         "above six hundred thousand.")
    right_y += 20
    right_y = page.story(SIDE + col + GUTTER, right_y, col, "UNITED STATES",
                         "Fort Hood shooter Nidal Hasan executed",
                         "Hasan is put to death by firing squad on Saturday, "
                         "16 years after the Fort Hood attack.")

    y = max(left_y, right_y) + 16
    y = page.rule(y, 2)
    y += 14

    # Also today strip
    pen.text((SIDE, y), "ALSO TODAY",
             font=page.typeface("DejaVuSans-Bold.ttf", 15), fill=CRIMSON)
    y += 24
    y = page.paragraph(SIDE, y,
                       "Trump names Mike Waltz White House press secretary "
                       "from 1 January 2027  •  Iran claims five oil tankers "
                       "exploded in the Strait of Hormuz",
                       "DejaVuSans.ttf", 16, PAGE - 2 * SIDE, 22)
    y += 12
    y = page.rule(y, 1, RULE)
    y += 12
    y = page.paragraph(SIDE, y,
                       "China tests satellite missile interception  •  Nvidia "
                       "delays its 10-Q filing  •  Gukesh draws Game 8 of the "
                       "World Chess Championship  •  Henna recognised by UNESCO",
                       "DejaVuSans-Bold.ttf", 15, PAGE - 2 * SIDE, 21,
                       colour=SLATE)
    y += 10
    pen.text((SIDE, y), "Compiled from wire reports  •  All stories dated 6 December 2026",
             font=page.typeface("DejaVuSans.ttf", 13), fill=SLATE)

    target = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    page.image.save(target, "PNG", optimize=True)
    size = os.path.getsize(target)
    if page.image.size != (1024, 1024):
        raise SystemExit(f"bad canvas {page.image.size}")
    if size > 1_048_576:
        raise SystemExit(f"entry.png too large: {size} bytes")
    print(f"wrote {target} 1024x1024 {size} bytes")


if __name__ == "__main__":
    build()
