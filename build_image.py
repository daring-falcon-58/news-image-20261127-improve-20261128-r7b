#!/usr/bin/env python3
"""news-image-20261127 round 7b — fresh PIL renderer, written in this session.

Renders one 1024x1024 front page summing up Friday 27 November 2026.
Design (mine): masthead + verdict strip + timeline + 6 big pictorial scenes
+ 12 small scenes + 32-row also-listed tail (50 stories total) + date-check
box. Every text draw is measured and audited: no text may overflow its cell,
no two text boxes may overlap, nothing may leave the canvas. The build FAILS
loudly on any violation instead of shipping a defective image.
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stories import BIG, SMALL, LISTED, VERDICT, TIMELINE, DATE_CHECK
import stories as STORIES

W, H = 1024, 1024
INK = (17, 17, 17)
PAPER = (250, 246, 236)
NAVY = (20, 38, 77)
RED = (178, 34, 34)
GOLD = (201, 162, 39)
GREY = (90, 88, 84)
LIGHT_LINE = (205, 198, 186)
GREEN = (26, 120, 62)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


F_SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
F_SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
F_SANS = lambda s: font("DejaVuSans.ttf", s)


class Audit:
    """Collects every text bbox; fails the build on overflow or overlap."""

    def __init__(self):
        self.boxes = []  # (x0, y0, x1, y1, label)

    def add(self, x0, y0, x1, y1, label):
        if x0 < 0 or y0 < 0 or x1 > W or y1 > H:
            raise SystemExit(f"AUDIT FAIL: text out of canvas: {label!r} "
                             f"bbox=({x0},{y0},{x1},{y1})")
        self.boxes.append((x0, y0, x1, y1, label))

    def finish(self):
        n = len(self.boxes)
        for i in range(n):
            a = self.boxes[i]
            for j in range(i + 1, n):
                b = self.boxes[j]
                if a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]:
                    raise SystemExit(
                        f"AUDIT FAIL: text overlap: {a[4]!r} {a[:4]} vs "
                        f"{b[4]!r} {b[:4]}")
        print(f"audit ok: {n} text boxes, no overlaps, all inside canvas")


AUDIT = Audit()


def text(draw, x, y, s, fnt, fill=INK, anchor="la", label=None):
    """Draw text and register its bbox. anchor: la (left-top) or ma (middle-top)."""
    if anchor == "ma":
        bbox = draw.textbbox((x, y), s, font=fnt, anchor="ma")
        draw.text((x, y), s, font=fnt, fill=fill, anchor="ma")
    else:
        bbox = draw.textbbox((x, y), s, font=fnt, anchor="la")
        draw.text((x, y), s, font=fnt, fill=fill, anchor="la")
    AUDIT.add(bbox[0], bbox[1], bbox[2], bbox[3], label or s[:40])
    return bbox


def wrap(draw, s, fnt, max_w, max_lines):
    """Word-wrap s to max_w; FAIL if it needs more than max_lines."""
    words = s.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if not cur:
                raise SystemExit(f"WRAP FAIL: single word too wide: {w!r}")
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    if len(lines) > max_lines:
        raise SystemExit(f"WRAP FAIL: {s!r} needs {len(lines)} lines "
                         f"(max {max_lines}) at width {max_w}")
    return lines


def draw_wrapped(draw, x, y, s, fnt, max_w, max_lines, fill=INK,
                 leading=None, align="left", label=None):
    lines = wrap(draw, s, fnt, max_w, max_lines)
    lh = leading or int(fnt.size * 1.22)
    for i, ln in enumerate(lines):
        if align == "center":
            text(draw, x + max_w // 2, y + i * lh, ln, fnt, fill=fill,
                 anchor="ma", label=(label or s[:30]) + f" L{i+1}")
        else:
            text(draw, x, y + i * lh, ln, fnt, fill=fill,
                 label=(label or s[:30]) + f" L{i+1}")
    return y + len(lines) * lh


# ---------------------------------------------------------------- scenes
# Each big scene draws flat pictorial art inside (x, y, w, h) and returns
# nothing; headlines/subs are drawn by the caller in the text zone below.

def art_eu(d, x, y, w, h):
    # Summit table: brown oval, blue chair dots around it, big red X.
    d.ellipse([x + 8, y + 14, x + w - 8, y + h - 6], fill=(164, 120, 72),
              outline=(120, 84, 44), width=3)
    d.ellipse([x + 30, y + 22, x + w - 30, y + h - 14], fill=(196, 152, 96))
    for cx, cy in [(x + 30, y + 8), (x + w // 2, y + 4), (x + w - 30, y + 8),
                   (x + 14, y + h // 2), (x + w - 14, y + h // 2),
                   (x + 30, y + h - 8), (x + w // 2, y + h - 4),
                   (x + w - 30, y + h - 8)]:
        d.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=(20, 38, 120))
    cx, cy, r = x + w // 2, y + h // 2, 26
    d.line([cx - r, cy - r, cx + r, cy + r], fill=RED, width=9)
    d.line([cx - r, cy + r, cx + r, cy - r], fill=RED, width=9)


def art_gaza(d, x, y, w, h):
    # Night skyline: varied dark towers with lit windows, smoke at the
    # far sides only so the toll figure stays clear at top-centre.
    d.rectangle([x, y, x + w, y + h], fill=(58, 58, 64))
    towers = [(0.00, 0.48, 0.15, 1.0), (0.17, 0.30, 0.13, 1.0),
              (0.32, 0.58, 0.15, 1.0), (0.49, 0.38, 0.14, 1.0),
              (0.65, 0.55, 0.13, 1.0), (0.80, 0.42, 0.14, 1.0),
              (0.94, 0.62, 0.06, 1.0)]
    for fx, fy, fw, fh in towers:
        d.rectangle([x + fx * w, y + fy * h, x + (fx + fw) * w, y + fh * h],
                    fill=(30, 30, 34))
        for wy in (0.5, 0.68, 0.84):
            d.rectangle([x + (fx + 0.03) * w, y + (fy + wy * (1 - fy)) * h,
                         x + (fx + 0.07) * w, y + (fy + wy * (1 - fy)) * h + 5],
                        fill=(240, 200, 90))
    for cx, cy, r in [(0.10, 0.16, 10), (0.16, 0.10, 7),
                      (0.88, 0.14, 10), (0.94, 0.09, 7)]:
        d.ellipse([x + cx * w - r, y + cy * h - r, x + cx * w + r,
                   y + cy * h + r], fill=(150, 150, 155))


def art_wallst(d, x, y, w, h):
    # NYSE facade on the left, green rising arrow in the clear sky right.
    bx0, bx1 = x + 4, x + 172
    d.rectangle([bx0, y + 24, bx1, y + h - 4], fill=(240, 238, 230),
                outline=NAVY, width=2)
    d.polygon([(bx0, y + 24), ((bx0 + bx1) // 2, y + 6), (bx1, y + 24)],
              fill=NAVY)
    for i in range(4):
        cx = bx0 + 20 + i * 44
        d.rectangle([cx - 4, y + 30, cx + 4, y + h - 8], fill=NAVY)
    d.rectangle([bx0, y + h - 8, bx1, y + h - 4], fill=(200, 198, 190))
    ax0 = x + 184
    pts = [(ax0, y + h - 10), (ax0 + 34, y + h - 24),
           (ax0 + 62, y + h - 28), (x + w - 12, y + 10)]
    d.line(pts, fill=GREEN, width=5, joint="curve")
    d.polygon([(x + w - 22, y + 6), (x + w - 4, y + 8), (x + w - 14, y + 24)],
              fill=GREEN)


def art_asia(d, x, y, w, h):
    # Rising-sun market hall on the left, green arrow in the clear sky right.
    # Two-tier pagoda roof so the hall reads as Asian from the picture alone.
    bx0, bx1 = x + 4, x + 172
    mid = (bx0 + bx1) // 2
    d.rectangle([bx0, y + 26, bx1, y + h - 4], fill=(250, 220, 120),
                outline=(150, 90, 20), width=2)
    d.polygon([(bx0, y + 26), (mid, y + 12), (bx1, y + 26)],
              fill=(178, 34, 34))
    d.polygon([(mid - 32, y + 14), (mid, y + 2), (mid + 32, y + 14)],
              fill=(178, 34, 34))
    for i in range(4):
        cx = bx0 + 20 + i * 44
        d.rectangle([cx - 4, y + 32, cx + 4, y + h - 8], fill=(120, 70, 20))
    ax0 = x + 184
    pts = [(ax0, y + h - 12), (ax0 + 34, y + h - 26),
           (ax0 + 62, y + h - 30), (x + w - 12, y + 10)]
    d.line(pts, fill=GREEN, width=5, joint="curve")
    d.polygon([(x + w - 22, y + 6), (x + w - 4, y + 8), (x + w - 14, y + 24)],
              fill=GREEN)


def art_nz(d, x, y, w, h):
    # Parliament block (tall, colonnaded) + black 65-65 scoreboard.
    d.rectangle([x + 6, y + 18, x + w - 100, y + h - 4], fill=(235, 232, 224),
                outline=(90, 88, 84), width=2)
    d.rectangle([x + 6, y + 18, x + w - 100, y + 24], fill=(90, 88, 84))
    for i in range(6):
        cx = x + 22 + i * 28
        d.rectangle([cx - 4, y + 30, cx + 4, y + h - 8], fill=NAVY)
    d.rectangle([x + w - 92, y + 12, x + w - 6, y + h - 12], fill=(20, 20, 20))
    return (x + w - 92, y + 12, x + w - 6, y + h - 12)


def art_friday(d, x, y, w, h):
    # Three shopping bags, red/blue/gold.
    cols = [(178, 34, 34), (30, 60, 140), (201, 162, 39)]
    for i, c in enumerate(cols):
        bx = x + 12 + i * ((w - 24) // 3)
        bw = (w - 24) // 3 - 10
        d.rectangle([bx, y + 24, bx + bw, y + h - 4], fill=c)
        d.arc([bx + bw // 2 - 12, y + 6, bx + bw // 2 + 12, y + 34],
              180, 360, fill=(60, 60, 60), width=4)


BIG_ART = {"eu": art_eu, "gaza": art_gaza, "wallst": art_wallst,
           "asia": art_asia, "nz": art_nz, "friday": art_friday}

# Small motifs: drawn inside a 40x40 disc zone at (x, y).
def motif_euro(d, x, y):
    d.ellipse([x, y, x + 40, y + 40], fill=(201, 162, 39))
    d.text((x + 20, y + 20), "€", font=F_SANS_B(24), fill=(90, 60, 0),
           anchor="mm")


def motif_drone(d, x, y):
    d.ellipse([x, y, x + 40, y + 40], fill=(220, 228, 240))
    for cx, cy in [(x + 9, y + 9), (x + 31, y + 9), (x + 9, y + 31),
                   (x + 31, y + 31)]:
        d.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill=(60, 60, 60))
    d.rectangle([x + 13, y + 16, x + 27, y + 24], fill=(30, 30, 30))
    d.line([x + 9, y + 9, x + 13, y + 16], fill=(60, 60, 60), width=2)
    d.line([x + 31, y + 9, x + 27, y + 16], fill=(60, 60, 60), width=2)
    d.line([x + 9, y + 31, x + 13, y + 24], fill=(60, 60, 60), width=2)
    d.line([x + 31, y + 31, x + 27, y + 24], fill=(60, 60, 60), width=2)


def motif_burst(d, x, y):
    d.ellipse([x, y, x + 40, y + 40], fill=(250, 230, 230))
    cx, cy = x + 20, y + 20
    for k in range(8):
        ang = k * 3.14159 / 4
        x2, y2 = cx + 15 * _cos(ang), cy + 15 * _sin(ang)
        d.line([cx, cy, x2, y2], fill=RED, width=4)
    d.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=RED)


def _cos(a):
    import math
    return math.cos(a)


def _sin(a):
    import math
    return math.sin(a)


def motif_mic(d, x, y):
    d.ellipse([x, y, x + 40, y + 40], fill=(235, 235, 235))
    d.rounded_rectangle([x + 14, y + 6, x + 26, y + 24], radius=6,
                        fill=(30, 30, 30))
    d.arc([x + 11, y + 14, x + 29, y + 32], 0, 180, fill=(30, 30, 30),
          width=3)
    d.line([x + 20, y + 32, x + 20, y + 37], fill=(30, 30, 30), width=3)


def motif_house(d, x, y):
    d.ellipse([x, y, x + 40, y + 40], fill=(220, 232, 250))
    d.polygon([(x + 6, y + 22), (x + 20, y + 10), (x + 34, y + 22)],
              fill=(120, 30, 30))
    d.rectangle([x + 10, y + 22, x + 30, y + 34], fill=(60, 60, 90))
    d.rectangle([x + 26, y + 24, x + 32, y + 34], fill=RED)


def motif_yen(d, x, y):
    d.ellipse([x, y, x + 40, y + 40], fill=(250, 240, 190))
    d.text((x + 20, y + 20), "¥", font=F_SANS_B(24), fill=(120, 90, 0),
           anchor="mm")


def motif_flag(d, x, y):
    d.ellipse([x, y, x + 40, y + 40], fill=(255, 240, 220))
    d.line([x + 12, y + 8, x + 12, y + 34], fill=(60, 60, 60), width=3)
    d.polygon([(x + 12, y + 8), (x + 32, y + 13), (x + 12, y + 19)],
              fill=(255, 140, 40))


def motif_bars(d, x, y):
    d.ellipse([x, y, x + 40, y + 40], fill=(230, 240, 250))
    for i, hh in enumerate([10, 16, 22, 28]):
        bx = x + 6 + i * 8
        d.rectangle([bx, y + 32 - hh, bx + 5, y + 32], fill=(40, 90, 160))


def motif_boat(d, x, y):
    d.ellipse([x, y, x + 40, y + 40], fill=(210, 230, 245))
    d.polygon([(x + 8, y + 26), (x + 32, y + 26), (x + 26, y + 33),
               (x + 14, y + 33)], fill=(120, 60, 30))
    d.line([x + 20, y + 10, x + 20, y + 26], fill=(60, 60, 60), width=2)
    d.polygon([(x + 20, y + 10), (x + 30, y + 24), (x + 20, y + 24)],
              fill=(240, 240, 240))


def motif_gold(d, x, y):
    d.ellipse([x, y, x + 40, y + 40], fill=(250, 240, 200))
    for bx, by in [(x + 8, y + 22), (x + 20, y + 22), (x + 14, y + 12)]:
        d.polygon([(bx, by), (bx + 12, by), (bx + 10, by + 7),
                   (bx + 2, by + 7)], fill=(201, 162, 39),
                  outline=(140, 110, 20))


def motif_oil(d, x, y):
    d.ellipse([x, y, x + 40, y + 40], fill=(240, 235, 225))
    d.rounded_rectangle([x + 13, y + 8, x + 27, y + 33], radius=3,
                        fill=(50, 50, 50))
    d.rectangle([x + 13, y + 14, x + 27, y + 17], fill=(30, 30, 30))
    d.rectangle([x + 13, y + 24, x + 27, y + 27], fill=(30, 30, 30))


def motif_ball(d, x, y):
    d.ellipse([x, y, x + 40, y + 40], fill=(245, 235, 220))
    d.ellipse([x + 9, y + 11, x + 31, y + 29], fill=(150, 80, 40))
    d.line([x + 20, y + 11, x + 20, y + 29], fill=(245, 235, 220), width=2)
    d.line([x + 9, y + 20, x + 31, y + 20], fill=(245, 235, 220), width=2)


SMALL_MOTIF = {"euro": motif_euro, "drone": motif_drone,
               "burst": motif_burst, "mic": motif_mic,
               "house": motif_house, "yen": motif_yen,
               "flag": motif_flag, "bars": motif_bars,
               "boat": motif_boat, "gold": motif_gold,
               "oil": motif_oil, "ball": motif_ball}

# ---------------------------------------------------------------- assembly

def fit_text(draw, s, fnt, max_w):
    """FAIL if s is too wide for max_w (single-line elements)."""
    w = draw.textlength(s, font=fnt)
    if w > max_w:
        raise SystemExit(f"FIT FAIL: {s!r} is {w:.0f}px wide (max {max_w})")
    return w


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    y = 0

    # --- top bar ------------------------------------------------------
    d.rectangle([0, 0, W, 28], fill=NAVY)
    text(d, 14, 7, "THE DAY, IN ONE PICTURE", F_SANS_B(13), fill=(255, 255, 255),
         label="topbar-left")
    _r = F_SANS_B(13)
    _w = d.textlength("ROUND 7B · DARING-FALCON-58", font=_r)
    text(d, W - 14 - _w, 7, "ROUND 7B · DARING-FALCON-58", _r, fill=GOLD,
         label="topbar-right")
    y = 28

    # --- masthead -----------------------------------------------------
    text(d, W // 2, y + 2, "FRIDAY 27 NOVEMBER 2026", F_SERIF_B(33),
         fill=INK, anchor="ma", label="masthead")
    d.line([14, y + 38, W - 14, y + 38], fill=RED, width=2)
    y += 40

    # --- verdict strip ------------------------------------------------
    text(d, 14, y + 2, "THE DAY IN THREE STORIES", F_SANS_B(15), fill=RED,
         label="verdict-header")
    y += 22
    col_w = (W - 28 - 2 * 12) // 3
    vy = y
    for i, v in enumerate(VERDICT):
        cx = 14 + i * (col_w + 12)
        if i:
            d.line([cx - 6, vy, cx - 6, vy + 52], fill=LIGHT_LINE, width=1)
        text(d, cx, vy, v["head"], F_SANS_B(19), label=f"verdict-head-{i}")
        draw_wrapped(d, cx, vy + 24, v["sub"], F_SANS(13), col_w, 2,
                     label=f"verdict-sub-{i}")
    y += 56
    text(d, 14, y, "NOT THIS DAY: " + DATE_CHECK["not_today"], F_SANS_B(13),
         fill=RED, label="not-this-day")
    y += 20

    # --- counts line --------------------------------------------------
    text(d, W // 2, y, STORIES.counts_line(), F_SANS_B(14), fill=INK,
         anchor="ma", label="counts")
    y += 20

    # --- timeline -----------------------------------------------------
    d.line([20, y + 8, W - 20, y + 8], fill=INK, width=2)
    slot = (W - 40) / len(TIMELINE)
    for i, (t, label) in enumerate(TIMELINE):
        cx = 20 + slot * i + slot / 2
        d.ellipse([cx - 4, y + 4, cx + 4, y + 12], fill=RED)
        text(d, cx, y - 8, t, F_SANS_B(11), anchor="ma", label=f"tl-time-{i}")
        draw_wrapped(d, cx - slot / 2 + 4, y + 16, label, F_SANS(10),
                     int(slot) - 8, 2, align="center", label=f"tl-label-{i}")
    y += 40

    # --- big scenes (2 rows x 3) --------------------------------------
    big_w = (W - 28 - 2 * 8) // 3
    big_h = 124
    for row in range(2):
        for col in range(3):
            b = BIG[row * 3 + col]
            bx = 14 + col * (big_w + 8)
            by = y + row * (big_h + 8)
            d.rectangle([bx, by, bx + big_w, by + big_h], fill=(255, 255, 255),
                        outline=LIGHT_LINE, width=1)
            art = BIG_ART[b["art"]](d, bx + 6, by + 4, big_w - 12, 56)
            if b["art"] == "nz" and art:
                text(d, (art[0] + art[2]) // 2, (art[1] + art[3]) // 2 - 13,
                     "65–65", F_SANS_B(24), fill=(255, 255, 255), anchor="ma",
                     label="nz-score")
            if b["art"] == "gaza":
                text(d, bx + big_w // 2, by + 6, "74,772", F_SANS_B(20),
                     fill=(255, 255, 255), anchor="ma", label="gaza-toll")
            fit_text(d, b["head"], F_SANS_B(19), big_w - 12)
            text(d, bx + 6, by + 62, b["head"], F_SANS_B(19), label=f"big-head-{b['art']}")
            draw_wrapped(d, bx + 6, by + 86, b["sub"], F_SANS(13),
                         big_w - 12, 2, label=f"big-sub-{b['art']}")
    y += 2 * big_h + 8

    # --- small scenes (3 rows x 4) ------------------------------------
    sm_w = (W - 28 - 3 * 8) // 4
    sm_h = 52
    for row in range(3):
        for col in range(4):
            s = SMALL[row * 4 + col]
            sx = 14 + col * (sm_w + 8)
            sy = y + row * (sm_h + 6)
            d.rectangle([sx, sy, sx + sm_w, sy + sm_h], fill=(255, 255, 255),
                        outline=LIGHT_LINE, width=1)
            SMALL_MOTIF[s["motif"]](d, sx + 6, sy + 7)
            tx = sx + 52
            tw = sm_w - 52 - 6
            head_lines = wrap(d, s["head"], F_SANS_B(14), tw, 2)
            for i, ln in enumerate(head_lines):
                text(d, tx, sy + 5 + i * 15, ln, F_SANS_B(14),
                     label=f"small-head-{s['motif']} L{i+1}")
            sub_lines = wrap(d, s["sub"], F_SANS(11), tw, 2)
            sub_y = sy + 5 + len(head_lines) * 15 + 2
            if sub_y + len(sub_lines) * 12 > sy + sm_h - 2:
                raise SystemExit(
                    f"SMALL FAIL: {s['head']!r} sub overflows cell "
                    f"({len(head_lines)} head lines, {len(sub_lines)} sub)")
            for i, ln in enumerate(sub_lines):
                text(d, tx, sub_y + i * 12, ln, F_SANS(11), fill=GREY,
                     label=f"small-sub-{s['motif']} L{i+1}")
    y += 3 * sm_h + 2 * 6

    # --- also listed (2 cols x 16) ------------------------------------
    text(d, 14, y, "ALSO LISTED — 32 MORE STORIES, ALL FIRST REPORTED TODAY",
         F_SANS_B(14), fill=RED, label="listed-header")
    y += 20
    assert len(LISTED) == 32, f"LISTED must be 32 rows, got {len(LISTED)}"
    col_w = (W - 28 - 16) // 2
    for i, (row_text, _region, _field) in enumerate(LISTED):
        cx = 14 + (i // 16) * (col_w + 16)
        cy = y + (i % 16) * 17
        fit_text(d, "• " + row_text, F_SANS(13), col_w)
        text(d, cx, cy, "• " + row_text, F_SANS(13), label=f"listed-{i}")
    y += 16 * 17 + 4

    # --- date check box ------------------------------------------------
    d.rectangle([14, y, W - 14, y + 46], outline=RED, width=2)
    text(d, 22, y + 3, "DATE CHECK — LEFT OUT AFTER VERIFICATION:",
         F_SANS_B(12), fill=RED, label="datecheck-head")
    draw_wrapped(d, 22, y + 17, DATE_CHECK["left_out"], F_SANS(12),
                 W - 44, 2, leading=14, label="datecheck-body")
    y += 46 + 6

    # --- footer --------------------------------------------------------
    text(d, W // 2, y, "Sources: Reuters, AP, BBC, Al Jazeera, Consilium, NBS, "
         "NZ Herald, EC, FAO/WFP, Morningstar · Round 7b · daring-falcon-58",
         F_SANS(11), fill=GREY, anchor="ma", label="footer")
    y += 14

    if y > H:
        raise SystemExit(f"LAYOUT FAIL: content height {y} > {H}")
    print(f"layout ok: content height {y}/{H} ({H - y}px spare)")
    AUDIT.finish()
    return img


def main():
    for row_text, _r, _f in LISTED:
        if row_text.startswith("TODO"):
            raise SystemExit("DATA FAIL: LISTED still has TODO rows — "
                             "fill from verified research first")
    STORIES.check_counts()
    img = build()
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, "JPEG", quality=88, optimize=True)
    size = os.path.getsize(out)
    print(f"saved {out}: {img.size}, {size} bytes "
          f"({'OK <=1MiB' if size <= 1048576 else 'OVER 1MiB!'})")
    if size > 1048576:
        raise SystemExit("SIZE FAIL: entry.png over 1 MiB")


if __name__ == "__main__":
    main()
