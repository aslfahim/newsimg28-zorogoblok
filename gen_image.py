#!/usr/bin/env python3
"""Render entry.png for news-image-20261128 — "The World Line".

Design: TRANSIT MAP. Each of the 8 news regions is a coloured metro line
crossing the page; every story is a station on its region's line, with the
five biggest stories of the day drawn as interchange hubs (double-ring
markers, bold labels). One dense 1024x1024 page, 40 dated stories.

Deterministic: fixed coordinates, fixed fonts, no randomness, no time or
network input. Two runs must produce byte-identical PNG output.
"""

import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

# --- palette -----------------------------------------------------------------
BG = (13, 20, 38)          # deep navy map board
PANEL = (19, 29, 52)       # slightly lighter band wash
INK = (240, 244, 250)      # near-white text
MUTED = (148, 163, 190)    # grey-blue secondary text
GOLD = (245, 176, 65)      # header accent / hub ring
GRID = (30, 42, 68)        # faint guide dots

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
F_TITLE = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")
F_BODY = os.path.join(FONT_DIR, "DejaVuSans.ttf")
F_BOLD = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")

# region -> (label lines, colour)
REGIONS = [
    ("ASIA", (255, 90, 95)),
    ("MIDDLE EAST", (245, 166, 35)),
    ("EUROPE", (74, 144, 217)),
    ("AFRICA", (61, 186, 111)),
    ("NORTH AMERICA", (155, 89, 182)),
    ("SOUTH AMERICA", (26, 188, 156)),
    ("OCEANIA", (236, 64, 122)),
    ("GLOBAL", (176, 190, 197)),
]

# (region index, headline, hub?) — all 40 CORE stories, 28 Nov 2026.
STORIES = [
    # Asia
    (0, "Kunar school blast kills 7 students, ~100 hurt", True),
    (0, "Taiwan votes in local polls; China sends 33 warplanes", True),
    (0, "Myanmar airstrike hits school, kills at least 30", False),
    (0, "N. Korean hackers launder $6.3bn crypto haul", False),
    # Middle East
    (1, "Houthi missile aimed at Riyadh intercepted", True),
    (1, "Israeli strike kills 2 MSF staff outside Gaza clinic", False),
    (1, "US disables tanker breaching Iran blockade", False),
    (1, "Iranian-made drone killed 2 Italians in Kuwait", False),
    (1, "Saudi-led strikes hit Sanaa; 11 killed in Taiz", False),
    # Europe
    (2, "Record 1,246 drones downed; Kyiv offers truce", True),
    (2, "Spain votes Sunday in snap election; right ahead", False),
    (2, "Germany passes record \u20ac556bn budget for 2027", False),
    (2, "EU budget talks collapse; \u20ac45bn Ukraine loan hangs", False),
    (2, "Tribunal rejects Argentina bid to halt Falklands drilling", False),
    (2, "Italy reach fourth straight Davis Cup final", False),
    # Africa
    (3, "Mackenzie guilty over 123 cult deaths", False),
    (3, "Senegal regain AFCON title on appeal", False),
    (3, "DR Congo Ebola tops 12,000 cases", False),
    (3, "S. Sudan voter registration ends", False),
    (3, "HIV prevention jabs reach Zambia", False),
    (3, "Guinea-Bissau delays vote to 2028", False),
    (3, "IS attack kills 13 guards in Niger", False),
    (3, "Cairo tanker fire kills 31", False),
    # North America
    (4, "Canada top court upholds Quebec religious-symbols ban", False),
    (4, "Trump calls pre-election GDP figures 'fake'", False),
    (4, "Black Friday online sales to top $13bn in US", False),
    (4, "US trade deficit widens as AI buildout lifts imports", False),
    (4, "Macy's 100th parade marches \u2014 a day late", False),
    (4, "Hackers breach US Air Force Cloud One platform", False),
    # South America
    (5, "Peru helicopter crash kills 8 in VRAEM valley", False),
    (5, "Argentina bans central bank printing money", False),
    (5, "Lula picks banker Trabuco as finance minister", False),
    (5, "El Ni\u00f1o rains flood cities in Peru and Ecuador", False),
    # Oceania
    (6, "Labor loses Victoria after 12 years", True),
    (6, "NZ final count leaves coalition one seat short", False),
    (6, "Australia drops Nathan Lyon for NZ Tests", False),
    # Global
    (7, "Stocks post best week in a year as Nvidia brings back Huang", False),
    (7, "BepiColombo reaches Mercury orbit despite glitch", False),
    (7, "WHO: measles deaths at historic low \u2014 but disease returns", False),
    (7, "UN warns hunger will deepen in 16 countries", False),
]

DATE = "28 NOV 2026"


def wrap_text(draw, text, font, max_w):
    """Greedy word wrap to a pixel width; returns list of lines."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=font) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_line(draw, y, colour, kink_x):
    """A metro line: horizontal, with one 45-degree jog for character."""
    draw.line([(96, y), (kink_x, y)], fill=colour, width=6)
    draw.line([(kink_x, y), (kink_x + 34, y + 16)], fill=colour, width=6)
    draw.line([(kink_x + 34, y + 16), (1004, y + 16)], fill=colour, width=6)
    # round caps
    for cx, cy in ((96, y), (1004, y + 16)):
        draw.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=colour)


def main():
    img = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(img)

    # faint dot grid for map-board texture
    for gx in range(24, W, 48):
        for gy in range(120, 940, 48):
            draw.ellipse([gx - 1, gy - 1, gx + 1, gy + 1], fill=GRID)

    # --- header --------------------------------------------------------------
    f_title = ImageFont.truetype(F_TITLE, 46)
    f_sub = ImageFont.truetype(F_BOLD, 15)
    f_tag = ImageFont.truetype(F_BOLD, 13)
    draw.text((24, 18), "THE WORLD LINE", font=f_title, fill=INK)
    draw.text((24, 72), "28 NOVEMBER 2026  \u00b7  40 STORIES  \u00b7  8 REGIONS  \u00b7  ONE DAY, ONE MAP",
              font=f_sub, fill=GOLD)
    # date badge, top right
    badge = "SATURDAY"
    bw = int(draw.textlength(badge, font=f_tag)) + 24
    draw.rounded_rectangle([W - 24 - bw, 26, W - 24, 56], radius=8,
                           outline=GOLD, width=2)
    draw.text((W - 24 - bw + 12, 33), badge, font=f_tag, fill=GOLD)
    draw.line([(24, 102), (W - 24, 102)], fill=(52, 66, 96), width=2)

    # --- region lines ---------------------------------------------------------
    f_region = ImageFont.truetype(F_BOLD, 12)
    f_head = ImageFont.truetype(F_BODY, 10)
    f_head_b = ImageFont.truetype(F_BOLD, 11)
    f_date = ImageFont.truetype(F_BODY, 8)

    top, bottom = 112, 936
    n_lines = len(REGIONS)
    band = (bottom - top) / n_lines

    # group stories per region, preserving research order
    per_region = [[] for _ in REGIONS]
    for region_idx, headline, hub in STORIES:
        per_region[region_idx].append((headline, hub))

    for i, (label, colour) in enumerate(REGIONS):
        y = int(top + band * i + band / 2)
        # alternating band wash
        if i % 2 == 0:
            draw.rectangle([0, int(top + band * i), W, int(top + band * (i + 1))],
                           fill=PANEL)
        # region label, left gutter (wrapped to two lines)
        words = label.split()
        if len(words) > 1:
            draw.text((12, y - 14), words[0], font=f_region, fill=colour)
            draw.text((12, y + 2), " ".join(words[1:]), font=f_region, fill=colour)
        else:
            draw.text((12, y - 7), label, font=f_region, fill=colour)

        stations = per_region[i]
        n = len(stations)
        kink_x = 300 + (i % 3) * 190
        draw_line(draw, y, colour, kink_x)

        # station x positions, evenly spaced across the line
        x0, x1 = 150, 985
        xs = [x0 + (x1 - x0) * k / (n - 1) for k in range(n)] if n > 1 else [(x0 + x1) / 2]
        spacing = (x1 - x0) / max(n - 1, 1)

        for k, (headline, hub) in enumerate(stations):
            x = xs[k]
            # line y at this x (account for the jog)
            ly = y + 16 if x > kink_x + 34 else y
            above = (k % 2 == 0)
            font = f_head_b if hub else f_head
            max_w = int(spacing - 10)
            lines = wrap_text(draw, headline, font, max_w)
            line_h = 13 if hub else 12
            block_h = len(lines) * line_h + 10
            if above:
                ty = ly - 12 - block_h
            else:
                ty = ly + 12
            for li, ln in enumerate(lines):
                tw = draw.textlength(ln, font=font)
                # clamp so edge stations never clip past the page margin
                cx = min(max(x, tw / 2 + 6), W - 6 - tw / 2)
                draw.text((cx - tw / 2, ty + li * line_h), ln, font=font, fill=INK)
            # date tag under the headline
            dw = draw.textlength(DATE, font=f_date)
            dcx = min(max(x, dw / 2 + 6), W - 6 - dw / 2)
            draw.text((dcx - dw / 2, ty + len(lines) * line_h + 1), DATE,
                      font=f_date, fill=MUTED)
            # station marker
            if hub:
                draw.ellipse([x - 11, ly - 11, x + 11, ly + 11],
                             outline=(255, 255, 255), width=2)
                draw.ellipse([x - 7, ly - 7, x + 7, ly + 7], fill=GOLD)
                draw.ellipse([x - 3, ly - 3, x + 3, ly + 3], fill=(13, 20, 38))
            else:
                draw.ellipse([x - 7, ly - 7, x + 7, ly + 7],
                             outline=(255, 255, 255), width=2)
                draw.ellipse([x - 4, ly - 4, x + 4, ly + 4], fill=colour)

    # --- footer: legend + sources --------------------------------------------
    draw.line([(24, 946), (W - 24, 946)], fill=(52, 66, 96), width=2)
    f_leg = ImageFont.truetype(F_BOLD, 11)
    f_src = ImageFont.truetype(F_BODY, 10)
    lx = 24
    ly = 960
    for label, colour in REGIONS:
        draw.rounded_rectangle([lx, ly + 1, lx + 12, ly + 13], radius=3, fill=colour)
        tw = draw.textlength(label, font=f_leg)
        draw.text((lx + 17, ly), label, font=f_leg, fill=INK)
        lx += 17 + int(tw) + 18
    draw.text((24, 982),
              "All 40 stories reported Saturday 28 November 2026.  Sources: AP, Reuters, AFP, WHO, UN, ESA, national courts and wires.",
              font=f_src, fill=MUTED)
    draw.text((24, 998),
              "Gold-ring stations are the day's five biggest stories.  The World Line \u2014 every region, one page.",
              font=f_src, fill=MUTED)

    img.save(OUT, format="PNG", optimize=True)
    print(f"wrote {OUT} {os.path.getsize(OUT)} bytes")


if __name__ == "__main__":
    main()
