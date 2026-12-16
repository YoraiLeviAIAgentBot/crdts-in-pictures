"""Scenes of Part 0 (Start here): one step with its three layers labelled, the three people, the ways to be offline."""
from components import draw as D
from components.draw import ANA, BEN, CARA, GREY, INK, T, Frame

FOLDER = "0-start-here"
VIOLET = "#7c3aed"


def label(f, n, text, x, y, col):
    f.add(f'<circle cx="{x+16}" cy="{y+16}" r="16" fill="{col}"/>' + T(str(n), x + 16, y + 23, 20, "#fff", True, "middle"))
    f.add(T(text, x + 42, y + 24, 22, col, True))


def one_step():
    f = Frame("One step of a story, with its three layers labelled", 3, ["deltas"])
    f.add(T("frame number", 40, 96, 19, GREY, True) + T("badge: the way or rule of this step", 290, 96, 19, GREY, True))
    f.y = 116
    y = f.y
    label(f, 1, "What you see: the screens", 24, y, "#b07d00")
    f.y += 44
    f.y += D.phones_row(f, [("Ana", [("bread", "n"), ("milk", "h")]), ("Ben", [("bread", "n"), ("eggs", "h")])], f.y, 240, 220) + 12
    f.add(D.panel(12, y - 8, f.w - 24, f.y - y + 4, "#d9a21b", "none", dash=True))
    f.y += 10
    label(f, 2, "What the phones hold and send: the cards", 24, f.y, "#0d9488")
    f.y += 40
    s, h = D.strip(16, f.y, f.w - 32, [("+ milk Ana#1", ANA), ("+ eggs Ben#1", BEN)], "Each change is a small card.")
    f.add(s)
    f.y += h + 16
    label(f, 3, "The rule: one line, If ..., then ...", 24, f.y, VIOLET)
    f.y += 40
    f.add(D.panel(16, f.y, f.w - 32, 56, "#d9ccf5", "#f2edfc", sw=2, rx=12) + D.use("the-rule", 28, f.y + 10, 36, 36))
    f.add(T("If a phone gets a card, then it applies the change.", 76, f.y + 36, 21, VIOLET, True))
    f.y += 56
    return f.svg()


def three_people():
    f = Frame("Ana in blue, Ben in purple, Cara in teal. Each has a phone with its own copy of the list")
    f.y = 20
    for i, (nm, col, line) in enumerate((("Ana", ANA, "the first person"), ("Ben", BEN, "the second person"), ("Cara", CARA, "the third person"))):
        x = 40 + i * 290
        f.add(D.icon(nm.lower(), x + 80, f.y, 60)[0])
        f.add(T(nm, x + 106, f.y + 96, 26, col, True, "middle") + T(line, x + 106, f.y + 126, 20, GREY, True, "middle"))
        f.add(D.phone(x, f.y + 146, nm, [("bread", "n")], 220)[0])
    f.y += 146 + D.phone_h(1) + 14
    s, h = D.strip(16, f.y, f.w - 32, [("Ana's copy: bread", ANA), ("Ben's copy: bread", BEN), ("Cara's copy: bread", CARA)],
                   "Each phone keeps its own copy. There is no one list in the sky.")
    f.add(s)
    f.y += h
    return f.svg()


def offline():
    f = Frame("Phones go offline: on a plane, in a tunnel, in a lift")
    f.y = 20
    for i, (iid, t, line) in enumerate((("plane", "On a plane", "offline for hours"), ("offline", "In a tunnel", "no signal at all"),
                                        ("weak-signal", "In a lift", "changes wait"))):
        x = 24 + i * 290
        f.add(D.panel(x, f.y, 270, 190, "#c8ccd2", "#fff", sw=2))
        s, w = D.icon(iid, 0, 0, 56)
        f.add(D.icon(iid, x + 135 - w / 2, f.y + 20, 56)[0])
        f.add(T(t, x + 135, f.y + 120, 24, INK, True, "middle") + T(line, x + 135, f.y + 154, 20, GREY, True, "middle"))
    f.y += 190
    return f.svg()


def scenes():
    p = FOLDER + "/pictures/src/"
    return {p + "01-how-to-read-1-one-step.svg": one_step(),
            p + "02-meet-ana-ben-and-cara-1-three-people.svg": three_people(),
            p + "02-meet-ana-ben-and-cara-2-offline.svg": offline()}
