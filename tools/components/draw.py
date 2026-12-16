"""Shared drawing parts for the scene files of the book.

Each function returns SVG text (or SVG text and a size). Icons are named by id (`#icon-<id>`),
never copied: tools/build.py copies the icon into the built picture.
The parts come from the lecture drawings: phone, chip (a card), card with a clock, trash can,
arrow, tick, cross, time line, the "holds" box, the frame header with its badge, the title card.

Used by tools/make_scenes.py. Standard library only.
"""
import json
import math
import re
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import build  # noqa: E402

ROOT = build.default_root()
FONT = build.FONT
W = 900  # every frame is 900 wide: GitHub shows it at about 830, so 22 px text stays about 20 px

INK, GREY, LIGHT, BG = "#1f2328", "#555b66", "#c8ccd2", "#ffffff"
ANA, BEN, CARA = "#2563eb", "#7c3aed", "#0d9488"
GRN, RED, AMB, AMB_FILL, AMB_TXT = "#2f9e44", "#c0392b", "#d98a00", "#ffe3b0", "#9a5a00"
TEAL_FILL, ROW_FILL, GREY_ROW = "#e6f4f1", "#eef0f3", "#8a8f98"
PEOPLE = {"Ana": ANA, "Ben": BEN, "Cara": CARA}

_ICONS = {d["id"]: d for d in json.loads(build._read(os.path.join(ROOT, "assets", "icons.json")))}
_BADGES = {d["id"]: d for d in json.loads(build._read(os.path.join(ROOT, "assets", "badges.json")))}


def esc(s):
    return build.esc(s).replace('"', "&quot;")


def tw(s, px, bold=True):
    return build.text_width(s, px) * (1.0 if bold else 0.92)


def wrap(s, px, width, bold=False):
    out, line = [], ""
    for word in s.split():
        t = (line + " " + word).strip()
        if tw(t, px, bold) <= width or not line:
            line = t
        else:
            out.append(line)
            line = word
    return out + ([line] if line else [])


def T(s, x, y, px=22, fill=INK, bold=False, anchor=None):
    a = f' text-anchor="{anchor}"' if anchor else ""
    b = ' font-weight="700"' if bold else ""
    return f'<text x="{x:.0f}" y="{y:.0f}" font-size="{px}" fill="{fill}"{b}{a}>{esc(s)}</text>'


def lines(s, x, y, px=22, width=400, fill=INK, bold=False, lh=None, anchor=None):
    """Wrapped text. Returns (svg, height used)."""
    lh = lh or round(px * 1.3)
    o = [T(t, x, y + px + i * lh, px, fill, bold, anchor) for i, t in enumerate(wrap(s, px, width, bold))]
    return "".join(o), len(o) * lh


def use(iid, x, y, w, h):
    if iid not in _ICONS:
        raise ValueError("unknown icon " + iid)
    return f'<use href="#icon-{iid}" x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}"/>'


def icon(iid, x, y, h):
    """An icon, h high, on a dark tile when the icon is drawn for a dark tile. Returns (svg, width)."""
    vb = build.read_icon(ROOT, iid)[0].split()
    w = h * float(vb[2]) / float(vb[3])
    if _ICONS[iid]["tile"] == "dark":
        return (f'<rect x="{x:.1f}" y="{y:.1f}" width="{w+12:.1f}" height="{h+12:.1f}" rx="8" fill="{INK}"/>'
                + use(iid, x + 6, y + 6, w, h)), w + 12
    return use(iid, x, y, w, h), w


def badge(bid, x, y, px=20):
    """The badge of a way or rule, as in assets/badges/. Returns (svg, width)."""
    b = _BADGES[bid]
    label = (b["parent"] + " > " + b["label"]) if b.get("parent") else b["label"]
    w = tw(label, px) + 74
    return (f'<rect x="{x}" y="{y}" width="{w:.0f}" height="40" rx="11" fill="{INK}" stroke="{b["colour"]}" stroke-width="4"/>'
            + use(b["icon"], x + 7, y + 5, 46, 30) + T(label, x + 60, y + 27, px, "#fff", True)), w


def chip(x, y, t, col, px=20, w=None):
    """A card: a coloured pill with white text. Returns (svg, width)."""
    w = w or tw(t, px) + 30
    return (f'<rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="34" rx="17" fill="{col}"/>'
            + T(t, x + w / 2, y + 24, px, "#fff", True, "middle")), w


def tchip(x, y, t, col, time=None, px=20):
    """A card with the time it was made: pill, clock icon, time. Returns (svg, width)."""
    s, w = chip(x, y, t, col, px)
    if time:
        s += use("clock", x + w + 6, y + 3, 28, 28) + T(time, x + w + 40, y + 25, px, INK, True)
        w += 40 + tw(time, px)
    return s, w


def tchip_fit(x, y, t, col, time=None, px=20, maxw=None):
    """A card with its time, kept inside maxw: if the one-line card is too wide, the card text
    breaks before " (" into a two-line card, and the time stays to its right. Returns (svg, width, height)."""
    s, w = tchip(x, y, t, col, time, px)
    if maxw is None or w <= maxw or " (" not in t:
        return s, w, 34
    a, b = t.split(" (", 1)
    b = "(" + b
    cw = max(tw(a, px), tw(b, px)) + 30
    s = (f'<rect x="{x:.0f}" y="{y:.0f}" width="{cw:.0f}" height="58" rx="17" fill="{col}"/>'
         + T(a, x + cw / 2, y + 24, px, "#fff", True, "middle") + T(b, x + cw / 2, y + 48, px, "#fff", True, "middle"))
    w = cw
    if time:
        s += use("clock", x + w + 6, y + 15, 28, 28) + T(time, x + w + 40, y + 37, px, INK, True)
        w += 40 + tw(time, px)
    return s, w, 58


def seen_card(x, y, t, seen, col, time=None, px=20):
    """An add card with its "has seen" field: the last id its writer had seen from each writer (a version vector).
    Line 1 is the card, line 2 "has seen: ...". Returns (svg, width, height)."""
    s2 = "has seen: " + seen
    cw = max(tw(t, px), tw(s2, 18)) + 30
    s = (f'<rect x="{x:.0f}" y="{y:.0f}" width="{cw:.0f}" height="58" rx="17" fill="{col}"/>'
         + T(t, x + cw / 2, y + 24, px, "#fff", True, "middle")
         + f'<line x1="{x+14:.0f}" y1="{y+31:.0f}" x2="{x+cw-14:.0f}" y2="{y+31:.0f}" stroke="#fff" stroke-opacity="0.5" stroke-width="1.5"/>'
         + T(s2, x + cw / 2, y + 49, 18, "#fff", True, "middle"))
    w = cw
    if time:
        s += use("clock", x + w + 6, y + 15, 28, 28) + T(time, x + w + 40, y + 37, px, INK, True)
        w += 40 + tw(time, px)
    return s, w, 58


def arrow(x1, y1, x2, y2, col=GREY, sw=4):
    a = math.atan2(y2 - y1, x2 - x1)
    L = 14
    p1 = (x2 - L * math.cos(a - 0.45), y2 - L * math.sin(a - 0.45))
    p2 = (x2 - L * math.cos(a + 0.45), y2 - L * math.sin(a + 0.45))
    return (f'<line x1="{x1:.0f}" y1="{y1:.0f}" x2="{x2-5*math.cos(a):.0f}" y2="{y2-5*math.sin(a):.0f}" stroke="{col}" '
            f'stroke-width="{sw}" stroke-linecap="round"/><path d="M{x2:.0f} {y2:.0f} L{p1[0]:.0f} {p1[1]:.0f} L{p2[0]:.0f} {p2[1]:.0f} Z" fill="{col}"/>')


def tick(x, y, c=GRN, s=1.0):
    return (f'<path d="M{x} {y} l{12*s:.0f} {14*s:.0f} l{26*s:.0f} {-30*s:.0f}" fill="none" stroke="{c}" stroke-width="7" '
            'stroke-linecap="round" stroke-linejoin="round"/>')


def cross(x, y, c=RED, s=1.0):
    d = 30 * s
    return (f'<path d="M{x} {y} l{d:.0f} {d:.0f} M{x+d:.0f} {y} l{-d:.0f} {d:.0f}" stroke="{c}" stroke-width="7" stroke-linecap="round"/>')


def panel(x, y, w, h, col=LIGHT, fill="#fff", dash=False, sw=3, rx=14):
    d = ' stroke-dasharray="8 5"' if dash else ""
    return f'<rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" rx="{rx}" fill="{fill}" stroke="{col}" stroke-width="{sw}"{d}/>'


ROW_H = 42


def phone_h(n, foot=False):
    return 50 + n * ROW_H + 10 + (44 if foot else 0)


def phone(x, y, who, rows, w=220, col=None, offline=False, title=None):
    """A phone screen: what the person SEES. rows: (text, style). Styles:
    n normal; h new (amber); g gone (red dashed, the text in red); x struck through; d grey, disabled (spinner);
    q not known yet (grey dotted outline, grey text); t hidden row (grey fill, dashed, grey text, the tombstone icon).
    Returns (svg, height)."""
    col = col or PEOPLE.get(who, GREY)
    h = phone_h(len(rows), offline)
    s = panel(x, y, w, h, col, "#fff", sw=4, rx=20)
    s += f'<path d="M{x} {y+20} a20 20 0 0 1 20 -20 h{w-40} a20 20 0 0 1 20 20 v20 h-{w} z" fill="{col}"/>'
    s += T(title or (who + "'s phone"), x + w / 2, y + 29, 21, "#fff", True, "middle")
    for i, (t, st) in enumerate(rows):
        yy = y + 50 + i * ROW_H
        fill = {"h": AMB_FILL, "g": "#fff", "x": "#fbe3e0", "d": "#e3e5e8", "q": "#fff", "t": "#f1f2f4"}.get(st, ROW_FILL)
        stroke = {"h": AMB, "g": RED, "x": RED, "d": "#aeb3ba", "q": GREY_ROW, "t": "#a9aeb6"}.get(st, LIGHT)
        dash = {"g": ' stroke-dasharray="6 4"', "q": ' stroke-dasharray="2 5"', "t": ' stroke-dasharray="5 4"'}.get(st, "")
        s += f'<rect x="{x+12}" y="{yy}" width="{w-24}" height="{ROW_H-8}" rx="8" fill="{fill}" stroke="{stroke}" stroke-width="2.5"{dash}/>'
        tc = RED if st in "gx" else (GREY if st in "dq" else (GREY_ROW if st == "t" else INK))
        s += T(t, x + 24, yy + 25, 21, tc, st in "hb")
        if st == "t":
            s += use("tombstone", x + w - 46, yy + 5, 24, 24)
        if st == "x":
            s += f'<line x1="{x+20}" y1="{yy+17}" x2="{x+w-20}" y2="{yy+17}" stroke="{RED}" stroke-width="3"/>'
        if st == "d":
            cx, cy = x + w - 34, yy + 17
            s += (f'<circle cx="{cx}" cy="{cy}" r="10" fill="none" stroke="#aeb3ba" stroke-width="4"/>'
                  f'<path d="M{cx} {cy-10} a10 10 0 0 1 10 10" fill="none" stroke="{GREY}" stroke-width="4"/>')
    if offline:
        s += use("offline", x + w - 62, y + h - 50, 50, 42) + T("offline", x + 16, y + h - 18, 20, GREY, True)
    return s, h


def holds(x, y, w, cards, label="holds"):
    """What a phone holds: a light teal box with the layer icon and its cards, one per line. Returns (svg, height).
    A card too long for one line is drawn as a taller card with two lines."""
    rows, cy = [], y + 42
    for c in cards:
        t, col = c[0], c[1]
        if tw(t, 19) > w - 44 and " (" in t:
            a, b = t.split(" (", 1)
            rows.append(f'<rect x="{x+10:.0f}" y="{cy:.0f}" width="{w-20:.0f}" height="56" rx="17" fill="{col}"/>'
                        + T(a, x + w / 2, cy + 23, 19, "#fff", True, "middle") + T("(" + b, x + w / 2, cy + 46, 19, "#fff", True, "middle"))
            cy += 62
        else:
            rows.append(chip(x + 10, cy, t, col, 19, w - 20)[0])
            cy += 40
    h = cy - y + 2
    s = panel(x, y, w, h, CARA, TEAL_FILL, sw=2, rx=10)
    s += use("what-phones-send", x + 8, y + 7, 28, 28) + T(label, x + 42, y + 29, 20, CARA, True)
    return s + "".join(rows), h


def timeline(x, y, w, start, end, acts):
    """A time line from `start` to `end` o'clock. acts: (name, colour, hour). Returns (svg, height)."""
    def X(hr):
        return x + 30 + (w - 120) * (hr - start) / (end - start)
    s = arrow(x + 10, y + 44, x + w - 70, y + 44, GREY, 3) + T("later", x + w - 60, y + 51, 21, GREY, True)
    hr = start
    while hr <= end:
        s += f'<line x1="{X(hr):.0f}" y1="{y+36}" x2="{X(hr):.0f}" y2="{y+52}" stroke="{GREY}" stroke-width="3"/>'
        s += T(f"{hr}:00", X(hr), y + 80, 20, GREY, False, "middle")
        hr += 1
    for name, col, hr in acts:
        s += f'<circle cx="{X(hr):.0f}" cy="{y+44}" r="10" fill="{col}"/>' + T(name, X(hr), y + 22, 21, col, True, "middle")
    return s, 92


def strip(x, y, w, cards, text=None):
    """The layer 'what the phones hold and send': a teal band with the layer icon and cards. Returns (svg, height)."""
    o, cx, cy = [], x + 58, y + 14
    for c in cards:
        t, col, time = c[0], c[1], (c[2] if len(c) > 2 else None)
        cw = tchip(0, 0, t, col, time)[1]
        if cx + cw > x + w - 12:
            cx, cy = x + 58, cy + 44
        o.append(tchip(cx, cy, t, col, time)[0])
        cx += cw + 14
    h = cy - y + 48
    tx = ""
    if text:
        tx, th = lines(text, x + 58, y + h - 6, 21, w - 72, INK)
        h += th + 6
    return panel(x, y, w, h, "#bfe3dc", TEAL_FILL, sw=2, rx=12) + use("what-phones-send", x + 12, y + 14, 34, 34) + "".join(o) + tx, h


def renumber(svg, n):
    """The same picture with another number in its frame circle (the 15-minute path shows its step number there)."""
    old = re.search(r'(<circle cx="38" cy="38" r="22" fill="[^"]+"/><text x="38" y="46"[^>]*>)(\d+)(</text>)', svg)
    if not old:
        raise ValueError("no frame circle to renumber")
    return svg[:old.start(2)] + str(n) + svg[old.end(2):]


class Frame:
    """One picture. Add parts with add(); `y` is where the next part goes. svg() closes it."""

    def __init__(self, title, n=None, badges=(), w=W):
        self.w, self.title, self.parts, self.y = w, title, [], 16
        if n is not None or badges:
            x = 16
            if n is not None:
                npx = 24 if len(str(n)) < 3 else 19  # "2.1" fits the circle at 19 px
                self.add(f'<circle cx="38" cy="38" r="22" fill="{INK}"/>' + T(str(n), 38, 45 if npx < 24 else 46, npx, "#fff", True, "middle"))
                x = 72
            px = 20  # badge text; smaller (never below 18 px) when the badges would pass the right edge
            while px > 18 and x + sum(badge(b, 0, 0, px)[1] + 12 for b in badges) - 12 > w - 16:
                px -= 1
            for b in badges:
                s, bw = badge(b, x, 18, px)
                self.add(s)
                x += bw + 12
            self.y = 76

    def add(self, s):
        self.parts.append(s)

    def svg(self, pad=16):
        h = round(self.y + pad)
        return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w}" height="{h}" viewBox="0 0 {self.w} {h}" font-family="{FONT}">'
                f'<title>{esc(self.title)}</title><rect width="{self.w}" height="{h}" rx="16" fill="{BG}" stroke="{LIGHT}" stroke-width="2"/>'
                + "".join(self.parts) + "</svg>\n")


def title_card(title, sub, badges, w=W):
    """The title card that opens a page: the same template everywhere."""
    f = Frame(title, w=w)
    sub_svg, sh = lines(sub, 32, 76, 22, w - 64, "#e6e8eb", True)
    x, bys = 32, 90 + sh
    bs = ""
    for b in badges:
        s, bw = badge(b, x, bys)
        if x + bw > w - 24:
            x, bys = 32, bys + 50
            s, bw = badge(b, x, bys)
        bs += s
        x += bw + 12
    h = bys + 62
    f.add(f'<rect x="0" y="0" width="{w}" height="{h}" rx="16" fill="{INK}"/>' + T(title, 32, 56, 32, "#fff", True) + sub_svg + bs)
    f.y = h - 16
    return f.svg()


def phones_row(f, people, y, w=220, gap=None, x0=None, offline=False, holds_cards=None, notes=None):
    """Draw phones side by side. people: list of (who, rows). Returns the height used."""
    n = len(people)
    gap = gap if gap is not None else (40 if n == 3 else 120)
    x0 = x0 if x0 is not None else (f.w - (n * w + (n - 1) * gap)) / 2
    hmax = 0
    for i, (who, rows) in enumerate(people):
        x = x0 + i * (w + gap)
        s, h = phone(x, y, who, rows, w, offline=offline)
        f.add(s)
        hh = h
        if holds_cards and holds_cards[i]:
            s2, h2 = holds(x, y + h + 10, w, holds_cards[i])
            f.add(s2)
            hh += 10 + h2
        if notes and notes[i]:
            f.add(T(notes[i], x + w / 2, y + hh + 28, 20, PEOPLE.get(who, GREY), True, "middle"))
            hh += 38
        hmax = max(hmax, hh)
    return hmax


def decide(f, rows, x=24, y=None, card_w=250, res_w=150, why_below=False):
    """What each phone does with each card, and why. rows: (card text, colour, time, result, result colour, why[, has seen]).
    A 7th item draws the card with its "has seen" field (seen_card).
    why_below=True puts the reason on its own line under the card, full width, for long cards."""
    y = f.y if y is None else y

    def card(r, x_, y_):
        if len(r) > 6 and r[6]:
            return seen_card(x_, y_, r[0], r[6], r[1], r[2])
        s_, w_ = tchip(x_, y_, r[0], r[1], r[2])
        return s_, w_, 34
    card_w = max([card_w] + [card(r, 0, 0)[1] for r in rows])
    res_w = max([res_w] + [tw(r[3], 20) + 30 for r in rows])
    for r in rows:
        res, rcol, why = r[3], r[4], r[5]
        s, cw, ch = card(r, x, y)
        f.add(s)
        rx, my = x + card_w + 30, y + ch / 2
        f.add(arrow(rx - 14, my, rx + 16, my, GREY, 3))
        f.add(chip(rx + 24, my - 17, res, rcol, 20, res_w)[0])
        if why_below:
            tx, th = lines(why, x + 20, y + ch + 10, 20, f.w - x - 64, INK, True, 25)
            f.add(tx)
            y += ch + 10 + th + 18
            continue
        tx, th = lines(why, rx + res_w + 40, y - 2, 20, f.w - (rx + res_w + 40) - 20, INK, True, 25)
        f.add(tx)
        y += max(ch + 12, th + 14)
    return y
