#!/usr/bin/env python3
"""Export the app icon (文 in a Tian Zi Ge, matching generate_app_icon.swift) as a
vector SVG for the website: website/assets/icon.svg (favicon + header brand mark).

Reads stroke outlines and medians for 文 from the app's hanzi_core.sqlite and
applies the same geometry as scripts/generate_app_icon.swift.

Usage:
    python3 website/tools/build_brand_icon.py
"""

import json
import os
import re
import sqlite3
import zlib

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DB = os.path.join(ROOT, "apps/ios/InkGrid/Resources/hanzi_core.sqlite")
OUT = os.path.join(ROOT, "website/assets/icon.svg")

GLYPH = "文"
DONE_STROKES = 2
ARROW_STROKE = 2

# Same palette as generate_app_icon.swift.
PAPER = "#FBF8F4"
INK = "#1E1E1E"
VERMILION = "#D94E34"
CURRENT_FILL = "#FDECE8"
GUIDE_FILL = "#F1EDE6"
GUIDE_STROKE = "#C9C2B8"

# Same geometry as generate_app_icon.swift (1024 x 1024 design space, top-left origin).
GRID_X = GRID_Y = 92.0
GRID_SIZE = 840.0
GRID_RADIUS = 137.0
GRID_LINE = 18.0
CROSS_LINE = 14.0
CROSS_DASH = "32 28"
CROSS_OPACITY = 0.42

GLYPH_X = GLYPH_Y = GRID_X + 63.0  # 155
GLYPH_SIZE = GRID_SIZE - 126.0  # 714
SCALE = GLYPH_SIZE / 1024.0
BASELINE_Y = 900.0


def fmt(v):
    s = f"{v:.2f}".rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


def view_point(x, y):
    return GLYPH_X + x * SCALE, GLYPH_Y + (BASELINE_Y - y) * SCALE


def transform_path(d):
    """Transform an absolute M/L/Q/C/Z path (hanzi-writer space) into view space."""
    tokens = re.findall(r"[MLQCZ]|-?\d*\.?\d+(?:[eE][-+]?\d+)?", d)
    out = []
    i = 0
    cmd = None
    while i < len(tokens):
        t = tokens[i]
        if t in "MLQCZ":
            cmd = t
            out.append(t)
            i += 1
            if cmd == "Z":
                continue
        if cmd in ("M", "L"):
            x, y = float(tokens[i]), float(tokens[i + 1])
            i += 2
            vx, vy = view_point(x, y)
            out.append(f"{fmt(vx)} {fmt(vy)}")
            cmd = "L" if cmd == "M" else cmd
        elif cmd == "Q":
            x1, y1, x, y = (float(tokens[i + k]) for k in range(4))
            i += 4
            c1 = view_point(x1, y1)
            p = view_point(x, y)
            out.append(f"{fmt(c1[0])} {fmt(c1[1])} {fmt(p[0])} {fmt(p[1])}")
        elif cmd == "C":
            x1, y1, x2, y2, x, y = (float(tokens[i + k]) for k in range(6))
            i += 6
            c1 = view_point(x1, y1)
            c2 = view_point(x2, y2)
            p = view_point(x, y)
            out.append(
                f"{fmt(c1[0])} {fmt(c1[1])} {fmt(c2[0])} {fmt(c2[1])} {fmt(p[0])} {fmt(p[1])}"
            )
    return " ".join(out)


def load_glyph():
    db = sqlite3.connect(DB)
    row = db.execute(
        "SELECT strokes_blob, medians_blob FROM characters WHERE char = ?", (GLYPH,)
    ).fetchone()
    db.close()
    strokes = json.loads(zlib.decompress(row[0], -15))
    medians = json.loads(zlib.decompress(row[1], -15))
    return strokes, medians


def main():
    strokes, medians = load_glyph()
    lines = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024" role="img" aria-label="InkGrid">',
        f'  <rect width="1024" height="1024" rx="229" fill="{PAPER}"/>',
        f'  <rect x="{fmt(GRID_X)}" y="{fmt(GRID_Y)}" width="{fmt(GRID_SIZE)}" height="{fmt(GRID_SIZE)}" rx="{fmt(GRID_RADIUS)}" fill="none" stroke="{VERMILION}" stroke-width="{fmt(GRID_LINE)}" stroke-linejoin="round"/>',
        f'  <path d="M512 92 V932 M92 512 H932" fill="none" stroke="{VERMILION}" stroke-opacity="{CROSS_OPACITY}" stroke-width="{fmt(CROSS_LINE)}" stroke-dasharray="{CROSS_DASH}" stroke-linecap="round"/>',
    ]
    for index, d in enumerate(strokes):
        path = transform_path(d)
        if index < DONE_STROKES:
            lines.append(
                f'  <path d="{path}" fill="{INK}" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/>'
            )
        elif index == ARROW_STROKE:
            lines.append(
                f'  <path d="{path}" fill="{CURRENT_FILL}" stroke="{VERMILION}" stroke-opacity="0.85" stroke-width="12" stroke-linejoin="round"/>'
            )
        else:
            lines.append(
                f'  <path d="{path}" fill="{GUIDE_FILL}" stroke="{GUIDE_STROKE}" stroke-width="10" stroke-linejoin="round"/>'
            )

    if len(medians) > ARROW_STROKE and len(medians[ARROW_STROKE]) >= 2:
        pts = [view_point(p[0], p[1]) for p in medians[ARROW_STROKE]]
        fx, fy = pts[0]
        lx, ly = pts[-1]
        dx, dy = lx - fx, ly - fy
        length = max(1.0, (dx * dx + dy * dy) ** 0.5)
        ux, uy = dx / length, dy / length
        ex, ey = fx + dx * 0.62, fy + dy * 0.62
        lines.append(
            f'  <path d="M{fmt(fx)} {fmt(fy)} L{fmt(ex)} {fmt(ey)}" fill="none" stroke="{VERMILION}" stroke-width="13" stroke-dasharray="16 15" stroke-linecap="round"/>'
        )
        bx, by = fx + dx * 0.70, fy + dy * 0.70
        tip = (bx + ux * 34, by + uy * 34)
        px, py = -uy, ux
        left = (bx - ux * 10 + px * 22, by - uy * 10 + py * 22)
        right = (bx - ux * 10 - px * 22, by - uy * 10 - py * 22)
        lines.append(
            f'  <path d="M{fmt(tip[0])} {fmt(tip[1])} L{fmt(left[0])} {fmt(left[1])} L{fmt(right[0])} {fmt(right[1])} Z" fill="{VERMILION}"/>'
        )
        lines.append(
            f'  <circle cx="{fmt(fx)}" cy="{fmt(fy)}" r="18" fill="{VERMILION}"/>'
        )

    lines.append("</svg>")
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print(f"wrote {os.path.relpath(OUT, ROOT)}")


if __name__ == "__main__":
    main()
