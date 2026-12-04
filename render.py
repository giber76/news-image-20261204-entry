#!/usr/bin/env python3
"""news-image-20261204 — render the front page for Friday 4 December 2026.

Written fresh in this session (4 Dec 2026). Dark "night desk" theme:
navy masthead, white lead card with a hand-drawn Bitcoin crash chart,
a 3x3 grid of story cards with drawn pictograms, an "ALSO TODAY" wire
list, and a markets ticker. Pillow only. Writes entry.png (1024x1024).
"""
import math
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "."), "entry.png")

# palette
NAVY = (13, 27, 48)        # deep night blue
NAVY2 = (24, 44, 74)       # panel blue
INK = (18, 24, 36)         # near-black text
PAPER = (244, 241, 234)    # warm paper
CARD = (255, 255, 255)
RED = (178, 28, 28)
GOLD = (201, 162, 61)
GREY = (94, 104, 120)
LINE = (205, 200, 188)
GREEN = (22, 120, 70)

FD = "/usr/share/fonts/truetype/dejavu/"
def F(name, size):
    return ImageFont.truetype(FD + name, size)

SERIF_B = lambda s: F("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: F("DejaVuSerif.ttf", s)
SANS = lambda s: F("DejaVuSans.ttf", s)
SANS_B = lambda s: F("DejaVuSans-Bold.ttf", s)

def wrap(draw, text, font, max_w):
    """Greedy word wrap; returns list of lines, all fitting max_w."""
    lines, cur = [], ""
    for word in text.split():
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

def fit(draw, text, font, max_w, max_lines):
    """Wrap text; raise if it cannot fit in max_lines (fail loud, fix text)."""
    lines = wrap(draw, text, font, max_w)
    if len(lines) > max_lines:
        raise SystemExit(f"TEXT OVERFLOW ({max_lines} lines max): {text!r} -> {lines}")
    return lines

def rrect(d, box, r, **kw):
    d.rounded_rectangle(box, radius=r, **kw)

# ---------------------------------------------------------------- stories
LEAD_HEAD = ["BITCOIN CRASHES 12%", "AS QUANTUM WARNING", "SHAKES CRYPTO"]
LEAD_DECK = ("The NSA and the White House warn that new AI findings threaten "
             "the encryption behind crypto. Bitcoin falls to $52,452, its "
             "lowest since 2024; $200bn wiped out and $2.64bn of bets "
             "liquidated in a single day.")

GRID = [
    ("chip", "TECH · WASHINGTON", "HUANG GRILLED ON CHINA CHIPS",
     "Senate presses the Nvidia chief on smuggled AI chips; he admits an affair with an employee."),
    ("globe", "AFRICA · UNITED NATIONS", "UN: FAMINE FLASHING RED",
     "Guterres seeks $2.8bn for the Horn of Africa as Sudan, South Sudan and Somalia face famine."),
    ("flag", "SUDAN · DIPLOMACY", "UAE QUITS SUDAN PEACE QUAD",
     "Abu Dhabi walks out of the international grouping over its approach to ending the war."),
    ("medal", "NORWAY · NOBEL", "TRUMP: NOBEL \u2018POLITICALLY CONTROLLED\u2019",
     "The president cheers the ouster of the Nobel Peace Prize committee chair in Oslo."),
    ("flame", "RED SEA · CONFLICT", "HOUTHI STRIKE KILLS SYRIAN NAVAL CHIEF",
     "Four Syrian officers die in an attack during a Saudi military exercise."),
    ("parl", "INDIA · PARLIAMENT", "INDIA PASSES WOMEN\u2019S RESERVATION BILLS",
     "Parliament clears the Constitution amendment and the delimitation bills."),
    ("wave", "NEPAL · DISASTER", "NEPAL: FLOOD TOLL NOW 5,366",
     "Thousands missing since the August floods are declared dead."),
    ("ship", "ASIA · DIPLOMACY", "KIM ENDS CHINA STATE VISIT",
     "North Korea\u2019s leader tours Tianjin and takes a cruise after meeting Xi Jinping."),
    ("sun", "CLIMATE · UNITED NATIONS", "STRONGEST EL NI\u00d1O EVER TO PEAK",
     "The UN says the record El Ni\u00f1o will peak in December and January."),
]

ALSO = [
    ("M5.5 quake shakes Turkey\u2019s \u00c7orum province",),
    ("Gukesh draws game 7 of the world chess title",),
    ("Canada\u2019s Carney drops the 2030 climate target",),
    ("Gold jumps to $3,733 as investors flee crypto",),
    ("AI-assisted Riemann proof puts $1m prize in doubt",),
    ("Russia launches more Rassvet satellites",),
    ("Trump signs the Affordability and Jobs Act",),
    ("CFTC moves to shield retail prediction traders",),
    ("US jobs report due today: ~86,000 payrolls seen",),
    ("Norway moves to axe the Nobel committee chief",),
    ("China drafts rules for human\u2013robot relationships",),
    ("Ethiopia backs a plan for PM Abiy as president",),
    ("German EV sales boom as pure EVs pass hybrids",),
    ("South Korea targets 2m EVs a year by 2030",),
    ("Harry and Meghan denied police protection",),
    ("Man Utd slide sparks relegation talk",),
    ("ADB approves $350m for Bangladesh schools",),
    ("Nepal launches Kathmandu Valley Vision 2040",),
]

TICKER = [("BTC", "$52,452", "\u221212%", RED),
          ("ETH", "$1,632", "\u22121.5%", RED),
          ("GOLD", "$3,733", "+2.0%", GREEN),
          ("S&P 500", "", "+0.1%", GREEN),
          ("NASDAQ", "", "+0.3%", GREEN),
          ("DOW", "", "\u22120.2%", RED),
          ("DOLLAR", "105.04", "+0.3%", GOLD)]

# ---------------------------------------------------------------- icons
def draw_icon(d, kind, x, y, s, color):
    """Small pictogram drawn from primitives inside a s x s box."""
    cx, cy = x + s // 2, y + s // 2
    if kind == "chip":  # microchip
        d.rectangle([x + 8, y + 8, x + s - 8, y + s - 8], outline=color, width=3)
        d.rectangle([x + 14, y + 14, x + s - 14, y + s - 14], fill=color)
        for t in (13, 20, 27):
            d.line([x + t, y + 3, x + t, y + 8], fill=color, width=2)
            d.line([x + t, y + s - 8, x + t, y + s - 3], fill=color, width=2)
            d.line([x + 3, y + t, x + 8, y + t], fill=color, width=2)
            d.line([x + s - 8, y + t, x + s - 3, y + t], fill=color, width=2)
    elif kind == "globe":
        d.ellipse([x + 4, y + 4, x + s - 4, y + s - 4], outline=color, width=3)
        d.ellipse([x + 13, y + 4, x + s - 13, y + s - 4], outline=color, width=2)
        d.line([x + 4, cy, x + s - 4, cy], fill=color, width=2)
    elif kind == "flag":
        d.line([x + 10, y + 5, x + 10, y + s - 5], fill=color, width=3)
        d.polygon([(x + 10, y + 6), (x + s - 7, y + 12), (x + 10, y + 19)], fill=color)
    elif kind == "medal":
        d.ellipse([x + 9, y + 6, x + s - 9, y + s - 12], outline=color, width=3)
        d.text((cx - 4, cy - 8), "*", font=SANS_B(16), fill=color)
        d.line([x + 13, y + s - 11, x + 19, y + s - 4], fill=color, width=2)
        d.line([x + s - 13, y + s - 11, x + s - 19, y + s - 4], fill=color, width=2)
    elif kind == "flame":
        d.polygon([(cx, y + 5), (x + s - 7, y + 20), (x + s - 10, y + 27),
                   (x + 15, y + 27), (x + s - 22, y + 17)], fill=color)
        d.ellipse([x + 12, y + 22, x + s - 12, y + s - 6], fill=color)
    elif kind == "parl":
        d.polygon([(x + 4, y + 14), (cx, y + 5), (x + s - 4, y + 14)], fill=color)
        for t in (9, 16, 23, 30):
            d.line([x + t, y + 16, x + t, y + s - 8], fill=color, width=3)
        d.line([x + 5, y + s - 6, x + s - 5, y + s - 6], fill=color, width=3)
    elif kind == "wave":
        for yy in (13, 21, 29):
            pts = []
            for i in range(0, s - 6, 4):
                pts.append((x + 4 + i, y + yy + (3 if (i // 4) % 2 else -3)))
            d.line(pts, fill=color, width=2)
    elif kind == "ship":
        d.polygon([(x + 6, y + 22), (x + s - 6, y + 22), (x + s - 11, y + 30),
                   (x + 11, y + 30)], fill=color)
        d.line([cx, y + 8, cx, y + 22], fill=color, width=3)
        d.polygon([(cx, y + 8), (cx + 11, y + 19), (cx, y + 19)], fill=color)
    elif kind == "sun":
        d.ellipse([x + 11, y + 11, x + s - 11, y + s - 11], fill=color)
        for a in range(0, 360, 45):
            r1, r2 = s // 2 - 3, s // 2 + 1
            x1 = cx + int(r1 * math.cos(math.radians(a)))
            y1 = cy + int(r1 * math.sin(math.radians(a)))
            x2 = cx + int(r2 * math.cos(math.radians(a)))
            y2 = cy + int(r2 * math.sin(math.radians(a)))
            d.line([x1, y1, x2, y2], fill=color, width=2)

ICON_COLORS = {"chip": (26, 92, 158), "globe": (22, 120, 70), "flag": (178, 28, 28),
               "medal": (168, 124, 22), "flame": (178, 28, 28), "parl": (26, 92, 158),
               "wave": (26, 92, 158), "ship": (22, 120, 70), "sun": (198, 110, 20)}

# ---------------------------------------------------------------- chart
def draw_chart(d, x0, y0, x1, y1):
    """Bitcoin intraday plunge: dark panel, red falling line, labels."""
    d.rectangle([x0, y0, x1, y1], fill=NAVY2)
    # gridlines
    for i in range(1, 4):
        gy = y0 + (y1 - y0) * i // 4
        d.line([x0 + 8, gy, x1 - 8, gy], fill=(52, 72, 104), width=1)
    # price path: 59,506 -> 52,452 with a bounce attempt
    pts_raw = [(0.00, 59506), (0.12, 58900), (0.25, 57100), (0.38, 55200),
               (0.50, 53800), (0.60, 55800), (0.72, 54100), (0.85, 52800),
               (1.00, 52452)]
    lo, hi = 51500, 60000
    def px(t):
        return x0 + 14 + t * (x1 - x0 - 28)
    def py(v):
        return y0 + 26 + (hi - v) / (hi - lo) * (y1 - y0 - 62)
    pts = [(px(t), py(v)) for t, v in pts_raw]
    # area fill under the line
    area = pts + [(px(1.0), y1 - 14), (px(0.0), y1 - 14)]
    d.polygon(area, fill=(178, 28, 28, 60))
    d.line(pts, fill=(255, 92, 92), width=4, joint="curve")
    for (qx, qy) in pts:
        d.ellipse([qx - 3, qy - 3, qx + 3, qy + 3], fill=(255, 255, 255))
    d.text((x0 + 12, y0 + 6), "$59,506", font=SANS_B(13), fill=(200, 205, 215))
    d.text((x1 - 78, y1 - 34), "$52,452", font=SANS_B(14), fill=(255, 120, 120))
    d.text((x0 + 12, y1 - 20), "BTC / USD \u00b7 4 DEC", font=SANS(11), fill=(160, 168, 182))

# ---------------------------------------------------------------- page
def main():
    img = Image.new("RGB", (W, H), NAVY)
    d = ImageDraw.Draw(img, "RGBA")

    # ---- masthead ----
    d.text((W // 2, 16), "THE WORLD IN ONE DAY", font=SERIF_B(52),
           fill=(255, 255, 255), anchor="ma")
    d.text((W // 2, 76), "F R I D A Y  \u00b7  4  D E C E M B E R  2 0 2 6",
           font=SANS_B(19), fill=GOLD, anchor="ma")
    d.line([24, 106, W - 24, 106], fill=GOLD, width=2)

    # ---- lead card ----
    rrect(d, [24, 118, 1000, 372], 10, fill=CARD)
    d.text((44, 132), "MARKETS  \u00b7  THE LEAD STORY", font=SANS_B(13), fill=RED)
    y = 156
    for line in LEAD_HEAD:
        d.text((44, y), line, font=SERIF_B(34), fill=INK)
        y += 42
    deck_lines = fit(d, LEAD_DECK, SANS(15), 566, 4)
    y = 300
    for line in deck_lines:
        d.text((44, y), line, font=SANS(15), fill=(52, 60, 74))
        y += 19
    # chart panel (right side of the lead card)
    draw_chart(d, 640, 132, 980, 330)
    d.text((640, 338), "\u221212%  \u00b7  LOWEST SINCE 2024",
           font=SANS_B(13), fill=RED)

    # ---- section: around the world ----
    def section_header(y, title):
        d.rectangle([24, y + 2, 30, y + 20], fill=RED)
        d.text((40, y), title, font=SANS_B(16), fill=(255, 255, 255))
        d.line([40 + d.textlength(title, font=SANS_B(16)) + 12, y + 11,
                1000, y + 11], fill=(52, 72, 104), width=1)
        return y + 30

    y = section_header(388, "AROUND THE WORLD")
    # 3 x 3 grid of cards
    cw, ch, gap = 317, 104, 12
    for i, (icon, kicker, head, deck) in enumerate(GRID):
        row, col = divmod(i, 3)
        x0 = 24 + col * (cw + gap)
        y0 = y + row * (ch + 8)
        rrect(d, [x0, y0, x0 + cw, y0 + ch], 8, fill=CARD)
        colr = ICON_COLORS[icon]
        draw_icon(d, icon, x0 + cw - 52, y0 + 10, 40, colr)
        d.text((x0 + 12, y0 + 10), kicker, font=SANS_B(10), fill=RED)
        head_lines = fit(d, head, SANS_B(15), cw - 70, 2)
        hy = y0 + 26
        for line in head_lines:
            d.text((x0 + 12, hy), line, font=SANS_B(15), fill=INK)
            hy += 18
        deck_lines = fit(d, deck, SANS(12), cw - 24, 2)
        dy = y0 + 64
        for line in deck_lines:
            d.text((x0 + 12, dy), line, font=SANS(12), fill=(72, 80, 96))
            dy += 15

    y = 388 + 30 + 3 * ch + 2 * 8 + 14   # 758
    y = section_header(y, "ALSO TODAY")
    # two columns of one-line wire items
    col_w = 476
    for i, (item,) in enumerate(ALSO):
        col, row = divmod(i, 9)
        x0 = 24 + col * (col_w + 24)
        iy = y + row * 19
        d.rectangle([x0, iy + 5, x0 + 7, iy + 12], fill=RED)
        # single line, must fit; fail loud if not
        if d.textlength(item, font=SANS(13)) > col_w - 14:
            raise SystemExit(f"ALSO ITEM TOO LONG: {item!r}")
        d.text((x0 + 14, iy), item, font=SANS(13), fill=(235, 238, 242))

    # ---- markets ticker ----
    ty0, ty1 = 956, 992
    rrect(d, [24, ty0, 1000, ty1], 8, fill=NAVY2)
    parts, widths = [], []
    f_lab, f_val = SANS_B(12), SANS_B(12)
    for lab, val, chg, color in TICKER:
        parts.append((lab, val, chg, color))
    # measure and lay out centred; fail loud if it cannot fit the strip
    segs = []
    total = 0
    for lab, val, chg, color in parts:
        w = d.textlength(lab + "  " + val + "  " + chg, font=f_lab) if val \
            else d.textlength(lab + "  " + chg, font=f_lab)
        segs.append(w)
        total += w
    SEP = 12
    total += (len(parts) - 1) * SEP
    if total > 976 - 16:
        raise SystemExit(f"TICKER OVERFLOW: {total:.0f}px > 960px")
    x = (W - total) // 2
    cy = (ty0 + ty1) // 2
    for i, ((lab, val, chg, color), w) in enumerate(zip(parts, segs)):
        d.text((x, cy), lab, font=f_lab, fill=(200, 205, 215), anchor="lm")
        x += d.textlength(lab + "  ", font=f_lab)
        if val:
            d.text((x, cy), val, font=f_val, fill=(255, 255, 255), anchor="lm")
            x += d.textlength(val + "  ", font=f_val)
        d.text((x, cy), chg, font=f_lab, fill=color, anchor="lm")
        x += d.textlength(chg, font=f_lab)
        if i < len(parts) - 1:
            x += SEP

    # ---- footer ----
    d.text((W // 2, 1002),
           "Sources: Reuters \u00b7 BBC \u00b7 WSJ \u00b7 Bloomberg \u00b7 AP \u00b7 UN \u00b7 NBC News  \u2014  "
           "every story happened, or was first reported, on Friday 4 December 2026.",
           font=SANS(11), fill=(150, 158, 172), anchor="ma")

    img.save(OUT, optimize=True)
    import os
    print(f"wrote {OUT}: {img.size}, {os.path.getsize(OUT):,} bytes")

if __name__ == "__main__":
    main()
