"""Scenes of Part 1 (The idea), chapters 01 to 03: one picture per frame.

The story: Ana, Ben and Cara share one shopping list ("bread"). Ana adds milk on a plane, Ben adds eggs in a tunnel.
Cara stays at home with a signal. Times on whole lists: Cara 5:00, Ana 6:00, Ben 7:00.
Ids: Ana#1 Ana's milk, Ben#1 Ben's eggs, Ben#2 Ben's delete of milk, Cara#1 Cara's jam (as in chapter 05 and chapter 10).
Every card has its own id: its writer's name and that writer's next number. Ben's delete card is written
"delete milk Ben#2 (names Ana#1)": its own id, Ben#2, and the id of the card it removes, Ana#1.
scenes() returns {path from the book root: svg text}.
Run on its own:  python3 tools/scenes/part1.py   (writes the scene files), then python3 tools/build.py.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from components import draw as D  # noqa: E402
from components.draw import ANA, BEN, CARA, GRN, RED, GREY, INK, AMB, AMB_TXT, T, Frame  # noqa: E402

PART = "1-the-idea"
C1, C2, C3 = PART + "/01-what-goes-wrong", PART + "/02-three-ways-to-share", PART + "/03-deltas-and-ids"
N, H, G, Dd, Q = "n", "h", "g", "d", "q"
MILK, EGGS = ("+ milk Ana#1", ANA), ("+ eggs Ben#1", BEN)
DEL = "delete milk Ben#2 (names Ana#1)"
ALL3 = [("bread", N), ("milk", N), ("eggs", N)]


def caption(f, s, col=INK, px=22, anchor="middle", bold=True):
    x = f.w / 2 if anchor == "middle" else 24
    s2, h = D.lines(s, x, f.y, px, f.w - 48, col, bold, anchor=anchor)
    f.add(s2)
    f.y += h + 10


def band(f, cards, text=None):
    s, h = D.strip(16, f.y, f.w - 32, cards, text)
    f.add(s)
    f.y += h + 8


def outbox(x, y, w, cards):
    """The outbox under a phone: the changes that wait for a signal. Returns (svg, height)."""
    return D.holds(x, y, w, cards or [("empty", GREY)], "outbox")


def both_arrow(x1, x2, y, col=GRN):
    return D.arrow(x1, y, x2, y, col, 4) + D.arrow(x2, y, x1, y, col, 4)


def place_row(f, items, y, w=220, gap=70):
    """Phones with their own offline flag and an optional box under each. items: (who, rows, offline, box cards or None)."""
    x0 = (f.w - (len(items) * w + (len(items) - 1) * gap)) / 2
    hmax, xs = 0, []
    for i, (who, rows, off, box) in enumerate(items):
        x = x0 + i * (w + gap)
        xs.append(x)
        s, h = D.phone(x, y, who, rows, w, offline=off)
        f.add(s)
        if box is not None:
            s2, h2 = outbox(x, y + h + 10, w, box)
            f.add(s2)
            h += 10 + h2
        hmax = max(hmax, h)
    return hmax, xs


# ---------------------------------------------------------------- chapter 01
def two_lists(step=None):
    """01.03 frame 2. step: the 15-minute path draws it with its step number in the circle."""
    f = Frame("Now the three phones show three different lists", step or 2, ["the-setup"])
    h, xs = place_row(f, [("Ana", [("bread", N), ("milk", H)], True, [("+ milk", ANA)]),
                          ("Ben", [("bread", N), ("eggs", H)], True, [("+ eggs", BEN)]),
                          ("Cara", [("bread", N)], False, [])], f.y)
    f.y += h + 14
    f.add(D.panel(120, f.y, 660, 60, RED, "#fdecea", sw=3) + T("different lists: no two phones match", 450, f.y + 39, 24, RED, True, "middle"))
    f.y += 76
    band(f, [("Ana: bread, milk", ANA), ("Ben: bread, eggs", BEN), ("Cara: bread", CARA)], "Each copy changed on its own. Nobody has seen the other changes.")
    return f.svg()


def ch01():
    sb = ["the-setup"]
    o = {"README-0-title": D.title_card("Chapter 01: What goes wrong", "Three phones share one list. Then the signal goes.", sb),
         "01-one-list-three-phones-0-title": D.title_card("One list, three phones", "Ana, Ben and Cara share one shopping list.", sb),
         "02-offline-is-normal-0-title": D.title_card("Offline is normal", "A phone with no signal can still edit. The change waits.", sb),
         "03-two-edits-two-lists-0-title": D.title_card("Two edits, two lists", "Ana adds milk. Ben adds eggs. Now the phones differ.", sb),
         "04-the-question-0-title": D.title_card("The question", "What should every phone show? And what do we demand?", sb)}

    f = Frame("Ana, Ben and Cara each have the list on their phone: bread. All three phones are connected", 1, sb)
    y0 = f.y
    h, xs = place_row(f, [(p, [("bread", N)], False, None) for p in ("Ana", "Ben", "Cara")], f.y)
    f.add(both_arrow(xs[0] + 228, xs[1] - 8, y0 + 70) + both_arrow(xs[1] + 228, xs[2] - 8, y0 + 70))
    f.y += h + 8
    caption(f, "all connected", GRN)
    band(f, [("copy: bread", ANA), ("copy: bread", BEN), ("copy: bread", CARA)], "Each phone keeps its own copy of the list.")
    o["01-one-list-three-phones-1-three-copies"] = f.svg()

    f = Frame("Ana boards a plane. Ben walks into a tunnel. Cara stays at home with a signal", 1, sb)
    f.add(D.use("plane", 60, f.y, 70, 36) + T("on a plane", 200, f.y + 28, 21, GREY, True, "middle"))
    f.add(D.use("offline", 360, f.y - 4, 48, 40) + T("in a tunnel", 480, f.y + 28, 21, GREY, True, "middle"))
    f.add(T("at home, signal", 740, f.y + 28, 21, GRN, True, "middle"))
    f.y += 52
    h, xs = place_row(f, [("Ana", [("bread", N)], True, []), ("Ben", [("bread", N)], True, []), ("Cara", [("bread", N)], False, [])], f.y)
    f.y += h + 8
    caption(f, "Ana and Ben cannot reach anyone. Nobody can reach them.", RED)
    band(f, [("outbox: empty", ANA), ("outbox: empty", BEN), ("outbox: empty", CARA)],
         "Each phone has an outbox. A change waits there until the phone can send it.")
    o["02-offline-is-normal-1-signal-goes"] = f.svg()

    def lone_edit(who, col, item, place, n):
        f = Frame(f"{who} adds {item}. The screen shows it at once. The change waits in the outbox", n, sb)
        y = f.y + 6
        s, h = D.phone(40, y, who, [("bread", N), (item, H)], 260, offline=True)
        f.add(s)
        s2, h2 = outbox(40, y + h + 10, 260, [("+ " + item, col)])
        f.add(s2)
        f.add(D.use(place, 340, y, 90 if place == "plane" else 60, 46 if place == "plane" else 50))
        f.add(D.lines(f"{who} taps add {item}. The phone does not wait. {item.capitalize()} is on the screen at once.", 340, y + 60, 22, 520, INK, True)[0])
        f.add(f'<line x1="340" y1="{y+230}" x2="560" y2="{y+230}" stroke="{GREY}" stroke-width="4" stroke-dasharray="10 8"/>')
        f.add(D.cross(600, y + 214) + T("cannot send yet", 650, y + 238, 22, RED, True))
        f.y = y + h + h2 + 22
        band(f, [(f"{who}'s outbox: + {item}", col)], "The change waits. It goes out when the signal comes back.")
        return f.svg()

    o["02-offline-is-normal-2-ana-edits"] = lone_edit("Ana", ANA, "milk", "plane", 2)
    o["03-two-edits-two-lists-1-ben-edits"] = lone_edit("Ben", BEN, "eggs", "offline", 1)

    o["03-two-edits-two-lists-2-different"] = two_lists()

    f = Frame("The signal comes back. What should every phone show? Three demands", 1, sb)
    rows = [("bread", N), ("?", Q), ("?", Q)]
    h, xs = place_row(f, [(p, rows, False, None) for p in ("Ana", "Ben", "Cara")], f.y)
    f.y += h + 16
    tw_, th = 270, 216
    for i, (n, line, draw) in enumerate((
            (1, "The same list on every phone", lambda x, y: D.icon("same-on-all", x + 105, y + 10, 50)[0]),
            (2, "Nothing is lost by accident", lambda x, y: D.chip(x + 40, y + 16, "milk", ANA)[0] + D.chip(x + 140, y + 16, "eggs", BEN)[0]),
            (3, "Nobody in charge: no one has to say yes first", lambda x, y: D.icon("server", x + 76, y + 6, 46)[0] + D.cross(x + 170, y + 12)))):
        x = 24 + i * (tw_ + 18)
        f.add(D.panel(x, f.y, tw_, th, AMB, "#fff6e0", sw=3))
        f.add(f'<circle cx="{x+26}" cy="{f.y+26}" r="16" fill="{AMB_TXT}"/>' + T(str(n), x + 26, f.y + 33, 20, "#fff", True, "middle"))
        f.add(draw(x, f.y + 40))
        f.add(D.lines(line, x + tw_ / 2, f.y + 104, 22, tw_ - 30, AMB_TXT, True, anchor="middle")[0])
    f.y += th + 12
    band(f, [("Ana's outbox: + milk", ANA), ("Ben's outbox: + eggs", BEN)], "Each change still waits in its outbox.")
    o["04-the-question-1-three-demands"] = f.svg()
    return {f"{C1}/pictures/src/{k}.svg": v for k, v in o.items()}


# ---------------------------------------------------------------- chapter 02
TREE = [
    (0, "set-list", "1  Send the whole list", "Each phone sends its whole list. Then one of two things:"),
    (1, "newest-whole-wins", "1a  Newest whole list wins", "The newest list replaces the others."),
    (1, "merge-whole", "1b  Merge the whole lists", "Keep every item of every list. Nothing is replaced."),
    (0, "server", "2  Ask the server", "One computer in the middle settles it, in one of two ways:"),
    (1, "lock", "2a  A lock", "Ask the server first. Edit only after a yes."),
    (1, "server", "2b  A server sets the order", "The server numbers every change. Every phone follows."),
    (0, "operation-card", "3  Operations", "Send only the change, as a small card: an operation."),
    (1, "clash", "then a clash rule", "If two operations hit one item, a fixed rule decides."),
]


def tree(f):
    f.add(T("How can three phones share an edit?", 24, f.y + 24, 24, INK, True))
    f.y += 44
    top_y, prev_lvl, prev_ly = [], 0, 0
    for lvl, iid, name, line in TREE:
        x, rowh = 52 + lvl * 64, 74
        f.add(D.panel(x, f.y, f.w - x - 20, rowh - 10, D.LIGHT, "#fff", sw=2, rx=12))
        s, iw = D.icon(iid, x + 10, f.y + 10, 32)
        f.add(s)
        tx = x + 10 + max(iw, 66) + 12
        f.add(T(name, tx, f.y + 26, 21, INK, True) + T(line, tx, f.y + 52, 19, GREY))
        ly = f.y + rowh / 2 - 5
        if lvl == 0:
            top_y.append(ly)
            f.add(f'<line x1="30" y1="{ly}" x2="{x}" y2="{ly}" stroke="{GREY}" stroke-width="3"/>')
        else:
            f.add(f'<line x1="86" y1="{ly}" x2="{x}" y2="{ly}" stroke="{GREY}" stroke-width="3"/>'
                  f'<line x1="86" y1="{prev_ly if prev_lvl else f.y-10}" x2="86" y2="{ly}" stroke="{GREY}" stroke-width="3"/>')
        prev_lvl, prev_ly = lvl, ly
        f.y += rowh
    f.add(f'<line x1="30" y1="{top_y[0]-24}" x2="30" y2="{top_y[-1]}" stroke="{GREY}" stroke-width="3"/>')


def server_box(f, x, y, numbered):
    """The server with its numbered list of changes. numbered: (text, colour)."""
    s, iw = D.icon("server", x, y, 54)
    f.add(s)
    px = x + iw + 16
    f.add(D.panel(px, y - 4, 300, 36 + 42 * max(1, len(numbered)), D.GREY, "#f3f4f6", sw=2, rx=10))
    f.add(T("the server's numbers", px + 16, y + 20, 19, GREY, True))
    for i, (t, c) in enumerate(numbered):
        f.add(D.chip(px + 16, y + 32 + i * 42, f"#{i+1}  {t}", c, 20)[0])


def effects(path=False):
    """02.01, the five tiles. path=True: the 15-minute path, which drops the pointers to other pages."""
    f = Frame("The three ways, each with a tiny picture of its effect on the list")
    tw_, th = 420, 250

    def whole(x, y):
        a, wa = D.tchip(x, y, "bread, milk", ANA, "6:00")
        b, wb = D.tchip(x, y + 42, "bread, eggs", BEN, "7:00")
        return a + b + D.cross(x + wa + 16, y + 4, RED, 0.8) + D.tick(x + wb + 14, y + 62, GRN, 0.9)

    def lock(x, y):
        return D.phone(x, y - 6, "Ana", [("+ add milk", Dd)], 220)[0] + T("waiting ...", x + 240, y + 70, 22, RED, True)

    def order(x, y):
        s = D.chip(x, y, "#1 + eggs", BEN)[0] + D.chip(x, y + 42, "#2 + milk", ANA)[0]
        return s + D.arrow(x + 150, y + 38, x + 200, y + 38) + D.icon("server", x + 214, y + 12, 40)[0]

    def deltas(x, y):
        return D.chip(x, y, MILK[0], ANA)[0] + D.chip(x, y + 42, EGGS[0], BEN)[0] + T("only the change", x + 224, y + 50, 20, GREY, True)

    def merged(x, y):
        a, wa = D.chip(x, y, "bread, milk", ANA)
        b, wb = D.chip(x + wa + 40, y, "bread, eggs", BEN)
        m = D.chip(x + 40, y + 46, "bread, milk, eggs", GRN)[0]
        return a + T("+", x + wa + 12, y + 26, 26, INK, True) + b + T("=", x + 8, y + 72, 26, INK, True) + m

    def ref(r):
        return "" if path else ", " + r

    for i, (bid, draw, line) in enumerate((
            ("newest-whole-wins", whole, "1a" + ref("page 02") + ". The later list replaces the other. Milk is lost."),
            ("merge-whole", merged, "1b" + ref("page 02") + ". The lists are merged. Milk and eggs both stay."),
            ("lock", lock, "2a" + ref("page 04") + ". No answer from the server, so no edit offline."),
            ("server-order", order, "2b" + ref("page 05") + ". The server numbers the changes. It needs a signal."),
            ("deltas", deltas, "3" + ref("chapter 03") + ". Only the changes travel. Nothing is replaced."))):
        x, y = 20 + (i % 2) * (tw_ + 20), f.y + (i // 2) * (th + 18)
        w_ = tw_ if i < 4 else 2 * tw_ + 20
        f.add(D.panel(x, y, w_, th, D.LIGHT, "#fff", sw=2))
        f.add(D.badge(bid, x + 14, y + 14, 19)[0])
        f.add(draw(x + 20, y + 72))
        f.add(D.lines(line, x + 20, y + th - 84, 20, w_ - 40, INK, True, 25)[0])
    f.y += 3 * (th + 18) - 18
    return f.svg()


def ch02():
    o = {"README-0-title": D.title_card("Chapter 02: Three ways to share", "Send the whole list, ask a server, or send only the change.",
                                         ["newest-whole-wins", "merge-whole", "lock", "server-order", "deltas"]),
         "01-the-option-tree-0-title": D.title_card("The option tree", "Every way to share an edit, before any detail.", ["all-the-options"]),
         "02-newest-list-wins-0-title": D.title_card("Way 1: send the whole list", "1a: the newest list replaces the others. 1b: the lists are merged.", ["newest-whole-wins", "merge-whole"]),
         "03-what-a-server-is-0-title": D.title_card("What a server is", "One computer in the middle that every phone can reach.", ["a-server"]),
         "04-a-lock-0-title": D.title_card("Way 2a: a lock", "Ask the server first. Edit only after a yes.", ["lock"]),
         "05-a-server-sets-the-order-0-title": D.title_card("Way 2b: a server sets the order", "The server numbers every change. Every phone follows.", ["server-order"]),
         "06-why-offline-wins-0-title": D.title_card("Why offline wins", "People edit with no signal. The phones must cope.", ["offline-is-normal"])}

    f = Frame("The tree of every option: three ways to share an edit, with two kinds of way 1, and under operations a clash rule", None, ["all-the-options"])
    f.y += 6
    tree(f)
    o["01-the-option-tree-1-the-tree"] = f.svg()

    o["01-the-option-tree-2-the-effects"] = effects()

    # ---- way 1, three phones
    nb = ["newest-whole-wins"]
    WL = [("Ana: bread, milk", ANA, "6:00"), ("Ben: bread, eggs", BEN, "7:00"), ("Cara: bread", CARA, "5:00")]
    f = Frame("The signal is back. Each phone has its whole list, with the time it was saved", 1, nb)
    h, xs = place_row(f, [("Ana", [("bread", N), ("milk", H)], False, None), ("Ben", [("bread", N), ("eggs", H)], False, None),
                          ("Cara", [("bread", N)], False, None)], f.y)
    for x, t in zip(xs, ("saved 6:00", "saved 7:00", "saved 5:00")):
        f.add(D.use("clock", x + 50, f.y + h + 8, 28, 28) + T(t, x + 86, f.y + h + 30, 21, INK, True))
    f.y += h + 50
    band(f, WL, "Each phone writes the time on its whole list when it saves it. Cara saved hers at 5:00.")
    o["02-newest-list-wins-1-who-has-what"] = f.svg()

    f = Frame("Each phone sends its whole list to the other two phones", 2, nb)
    h, xs = place_row(f, [("Ana", [("bread", N), ("milk", N)], False, None), ("Ben", [("bread", N), ("eggs", N)], False, None),
                          ("Cara", [("bread", N)], False, None)], f.y)
    f.y += h + 8
    for x, (t, c, tm) in zip(xs, WL):
        f.add(D.arrow(x + 110, f.y, x + 110, f.y + 40, c, 4))
        f.add(D.tchip(x, f.y + 50, t.split(": ")[1], c, tm)[0])
    f.y += 96
    caption(f, "Each list goes to the other two phones.", GREY)
    band(f, WL, "Now every phone holds three whole lists: its own and two others.")
    o["02-newest-list-wins-2-lists-travel"] = f.svg()

    f = Frame("Each phone puts the three times on a time line. 7:00 is the latest, so Ben's list stays", 3, nb)
    s, h = D.timeline(24, f.y, f.w - 48, 4, 8, [("Cara", CARA, 5), ("Ana", ANA, 6), ("Ben", BEN, 7)])
    f.add(s)
    f.y += h + 10
    f.y = D.decide(f, [("Cara's whole list", CARA, "5:00", "thrown away", RED, "5:00 is the earliest."),
                       ("Ana's whole list", ANA, "6:00", "thrown away", RED, "6:00 is earlier. Milk goes with it."),
                       ("Ben's whole list", BEN, "7:00", "kept", GRN, "7:00 is the latest. It replaces the others.")], card_w=270, res_w=150)
    band(f, [("kept: bread, eggs", BEN, "7:00")], "Every phone makes the same choice, because every phone sees the same three times.")
    o["02-newest-list-wins-3-compare-times"] = f.svg()

    f = Frame("All three phones show bread and eggs. Ana's milk is gone, and nobody is told", 4, nb)
    h, xs = place_row(f, [("Ana", [("bread", N), ("eggs", H), ("milk", G)], False, None), ("Ben", [("bread", N), ("eggs", N)], False, None),
                          ("Cara", [("bread", N), ("eggs", H)], False, None)], f.y)
    f.y += h + 12
    caption(f, "The phones match. But milk is gone, and nobody is told.", RED, 24)
    band(f, [("all hold: bread, eggs", BEN, "7:00")], "Ana's whole list was thrown away. Her milk was on it.")
    o["02-newest-list-wins-4-milk-is-gone"] = f.svg()

    # ---- way 1b: the same whole lists, merged
    f = Frame("Way 1b: each phone merges the three whole lists. Nothing is thrown away", 5, ["merge-whole"])
    caption(f, "The same three whole lists travel. Now each phone merges them.", GREY)
    x = 40
    for i, (t_, c) in enumerate((("bread, milk", ANA), ("bread, eggs", BEN), ("bread", CARA))):
        s, w = D.chip(x, f.y, t_, c)
        f.add(s)
        x += w + 10
        f.add(T("+" if i < 2 else "=", x + 6, f.y + 26, 26, INK, True))
        x += 34
    f.add(D.chip(x, f.y, "bread, milk, eggs", GRN)[0])
    f.y += 56
    h, xs = place_row(f, [("Ana", [("bread", N), ("milk", N), ("eggs", H)], False, None),
                          ("Ben", [("bread", N), ("milk", H), ("eggs", N)], False, None),
                          ("Cara", [("bread", N), ("milk", H), ("eggs", H)], False, None)], f.y)
    f.y += h + 12
    caption(f, "Every phone shows bread, milk and eggs. Nothing is lost.", GRN, 24)
    band(f, [("merged: bread, milk, eggs", GRN)], "The merge keeps every item that is on any list. This way of sharing is called state-based.")
    o["02-newest-list-wins-5-merge"] = f.svg()

    f = Frame("Way 1b and a delete: Ben deletes milk, but the merge brings it back", 6, ["merge-whole"])
    caption(f, "Later, Ben buys the milk and deletes it. Ana has no signal, so her list still has milk. Then her signal comes back, and the whole lists merge.", GREY)
    x = 24
    for i, (t_, c) in enumerate((("Ana: bread, milk, eggs", ANA), ("Ben: bread, eggs", BEN))):
        s_, w = D.chip(x, f.y, t_, c)
        f.add(s_)
        x += w + 10
        f.add(T("+" if i < 1 else "=", x + 6, f.y + 26, 26, INK, True))
        x += 34
    f.add(D.chip(x, f.y, "bread, milk, eggs", GRN)[0])
    f.add(D.icon("trash", 400, f.y + 44, 34)[0] + T("Ben deleted milk: it is not on his list", 446, f.y + 70, 20, BEN, True))
    f.y += 96
    h, xs = place_row(f, [("Ana", [("bread", N), ("milk", N), ("eggs", N)], False, None),
                          ("Ben", [("bread", N), ("milk", H), ("eggs", N)], False, None),
                          ("Cara", [("bread", N), ("milk", N), ("eggs", N)], False, None)], f.y)
    f.y += h + 12
    caption(f, "Milk is back on Ben's phone. The merge undid his delete.", RED, 24)
    band(f, [("merged: bread, milk, eggs", GRN)], "Ben's list only lacks milk. Nothing on it says that milk was deleted. So the merge keeps the milk on Ana's list.")
    o["02-newest-list-wins-6-delete-comes-back"] = f.svg()

    # ---- what a server is
    f = Frame("Two ways to connect: phones talk to each other, or every phone talks to one server", None, ["a-server"])
    f.y += 4
    pw, ph = 420, 380
    for i, (head, sub, with_server) in enumerate((("Without a server", "Each phone talks to the others.", False),
                                                  ("With a server", "Each phone talks to the server.", True))):
        x = 20 + i * (pw + 20)
        f.add(D.panel(x, f.y, pw, ph, D.LIGHT, "#fff", sw=2))
        f.add(T(head, x + pw / 2, f.y + 34, 23, INK, True, "middle") + T(sub, x + pw / 2, f.y + 64, 20, GREY, True, "middle"))
        cx, cy = x + pw / 2, f.y + 215
        pos = {"Ana": (cx - 140, cy - 60), "Ben": (cx + 140, cy - 60), "Cara": (cx, cy + 90)}
        if with_server:
            for nm, (px, py) in pos.items():
                f.add(f'<line x1="{px:.0f}" y1="{py:.0f}" x2="{cx:.0f}" y2="{cy:.0f}" stroke="{GREY}" stroke-width="3"/>')
            s, sw = D.icon("server", 0, 0, 50)
            f.add(D.icon("server", cx - sw / 2, cy - 31, 50)[0])
        else:
            for a, b in (("Ana", "Ben"), ("Ben", "Cara"), ("Cara", "Ana")):
                (x1, y1), (x2, y2) = pos[a], pos[b]
                f.add(f'<line x1="{x1:.0f}" y1="{y1:.0f}" x2="{x2:.0f}" y2="{y2:.0f}" stroke="{GREY}" stroke-width="3"/>')
        for nm, (px, py) in pos.items():
            f.add(f'<circle cx="{px:.0f}" cy="{py:.0f}" r="34" fill="#fff" stroke="{D.PEOPLE[nm]}" stroke-width="3"/>')
            f.add(D.icon(nm.lower(), px - 22, py - 24, 44)[0])
            f.add(T(nm, px, py + 56 if nm == "Cara" else py - 42, 20, D.PEOPLE[nm], True, "middle"))
    f.y += ph + 10
    caption(f, "A server is one computer in the middle. Every phone can reach it, when it has a signal.", INK, 21)
    o["03-what-a-server-is-1-the-middle"] = f.svg()

    # ---- way 2a, a lock (a fresh start: the list is bread only; Ana wants milk, Ben eggs, Cara jam)
    lb = ["lock"]
    SPIN = ("+ add milk", Dd)

    def lock_row(f, rows, ana_off=True, wants=None):
        h, xs = place_row(f, [("Ana", rows[0], ana_off, None), ("Ben", rows[1], False, None), ("Cara", rows[2], False, None)], f.y)
        if wants:
            for x, (t, c) in zip(xs, wants):
                f.add(T(t, x + 110, f.y + h + 28, 20, c, True, "middle"))
            h += 40
        f.y += h + 10

    f = Frame("A fresh start, with a lock. All phones show bread. Ana is on a plane and taps add milk. The button spins", 1, lb)
    for x, (iid, t, c) in zip((65, 355, 645), (("plane", "on a plane", GREY), (None, "just left the tunnel", GRN), (None, "at home", GRN))):
        if iid:
            f.add(D.use(iid, x, f.y, 60, 32))
        f.add(T(t, x + (150 if iid else 110), f.y + 26, 20, c, True, "middle"))
    f.y += 46
    lock_row(f, [[("bread", N), SPIN], [("bread", N)], [("bread", N)]], wants=[("wants milk", ANA), ("wants eggs", BEN), ("wants jam", CARA)])
    band(f, [("Ana asks: may I edit?", ANA)], "With a lock, a phone must ask the server before it edits. The button spins until a yes comes.")
    o["04-a-lock-1-ana-taps"] = f.svg()

    f = Frame("Ben and Cara ask at the same moment. Cara's question arrives first, so she gets the yes. Ben must wait", 2, lb)
    y = f.y + 10
    sx, sy = 700, y + 215
    f.add(D.icon("server", sx, sy - 27, 54)[0] + T("the server", sx + 45, sy - 40, 21, GREY, True, "middle"))
    f.add(D.icon("lock", sx + 24, sy + 40, 34)[0] + T("one yes at a time", sx + 45, sy + 100, 20, GREY, True, "middle"))
    f.add(D.icon("ana", 24, y + 4, 46)[0] + T("Ana, on a plane", 24, y + 80, 20, ANA, True) + D.chip(84, y + 14, "may I edit?", ANA, 21)[0])
    f.add(f'<line x1="250" y1="{y+31}" x2="470" y2="{y+31}" stroke="{GREY}" stroke-width="4" stroke-dasharray="10 8"/>')
    f.add(D.cross(486, y + 16) + D.use("offline", 530, y + 8, 54, 46) + T("never arrives", 520, y + 80, 21, RED, True))
    for who, ry, ans, col in (("Ben", y + 120, "wait", RED), ("Cara", y + 250, "yes", GRN)):
        pc = D.PEOPLE[who]
        f.add(D.icon(who.lower(), 24, ry + 4, 46)[0] + T(who, 24, ry + 80, 20, pc, True) + D.chip(84, ry + 14, "may I edit?", pc, 21)[0])
        dy = -24 if who == "Ben" else 8
        f.add(D.arrow(250, ry + 20, sx - 14, sy + dy, GREY, 4))
        f.add(D.arrow(sx - 14, sy + dy + 16, 250, ry + 50, col, 4))
        f.add(D.chip(290, ry + 64, ans, col, 21)[0])
    f.y = y + 350
    band(f, [("Ana: no answer", RED), ("Ben: wait", RED), ("Cara: yes", GRN)], "The server gives the yes to one phone. The other phone waits for its turn.")
    o["04-a-lock-2-no-answer"] = f.svg()

    f = Frame("Cara adds jam and gives the lock back. Then Ben gets his yes and adds eggs. Ana's button still spins", 3, lb)
    lock_row(f, [[("bread", N), SPIN], [("bread", N), ("jam", H), ("eggs", H)], [("bread", N), ("jam", H), ("eggs", H)]])
    caption(f, "Each change goes through the server to every phone it can reach. Ana's phone gets nothing.", INK, 21)
    band(f, [("1  Cara: + jam, lock back", CARA), ("2  Ben: yes, + eggs", BEN), ("Ana: no answer yet", RED)],
         "The two edits come one after the other, never at once. So they cannot clash.")
    o["04-a-lock-3-ana-waits"] = f.svg()

    f = Frame("Ana lands. Her phone gets jam and eggs. Her question reaches the server. She gets a yes and adds milk", 4, lb)
    end = [("bread", N), ("jam", N), ("eggs", N), ("milk", H)]
    lock_row(f, [[("bread", N), ("jam", H), ("eggs", H), ("milk", H)], end, end], ana_off=False)
    caption(f, "All three phones show the same list. Nothing is lost. But Ana waited the whole flight.", GRN, 21)
    band(f, [("Ana: yes, + milk", ANA)], "Ana could add milk only once she could reach the server.")
    o["04-a-lock-4-ana-lands"] = f.svg()

    # ---- way 2b, a server sets the order
    ob = ["server-order"]

    def order_frame(n, title, numbered, ana_off, rows, ups, downs=False):
        f = Frame(title, n, ob)
        server_box(f, 230, f.y + 6, numbered)
        f.y += 40 + 42 * max(1, len(numbered)) + 50
        items = [("Ana", rows[0], ana_off, [("+ milk", ANA)] if ana_off else None), ("Ben", rows[1], False, None), ("Cara", rows[2], False, None)]
        h, xs = place_row(f, items, f.y)
        for i, x in enumerate(xs):
            cx = x + 110
            if downs:
                f.add(D.arrow(cx, f.y - 40, cx, f.y - 6, GRN, 4))
            elif i in ups:
                f.add(D.arrow(cx, f.y - 6, cx, f.y - 40, (ANA, BEN, CARA)[i], 4))
        f.y += h + 10
        return f

    f = order_frame(1, "Ben leaves the tunnel first. His change goes to the server. It gets number 1", [("+ eggs (Ben)", BEN)], True,
                    [[("bread", N), ("milk", H)], [("bread", N), ("eggs", H)], [("bread", N)]], [1])
    band(f, [("#1 + eggs", BEN), ("Ana's outbox: + milk", ANA)], "Ana is still on the plane. Her change has no number yet.")
    o["05-a-server-sets-the-order-1-ben-first"] = f.svg()

    f = order_frame(2, "Ana lands. Her change reaches the server second. It gets number 2", [("+ eggs (Ben)", BEN), ("+ milk (Ana)", ANA)], False,
                    [[("bread", N), ("milk", H)], [("bread", N), ("eggs", H)], [("bread", N)]], [0])
    band(f, [("#1 + eggs", BEN), ("#2 + milk", ANA)], "The numbers follow the order the changes arrived in, not the phone clocks.")
    o["05-a-server-sets-the-order-2-ana-second"] = f.svg()

    f = order_frame(3, "The server sends both changes, with their numbers, to every phone. Each phone applies 1, then 2",
                    [("+ eggs (Ben)", BEN), ("+ milk (Ana)", ANA)], False,
                    [[("bread", N), ("eggs", H), ("milk", N)], [("bread", N), ("eggs", N), ("milk", H)], [("bread", N), ("eggs", H), ("milk", H)]], [], True)
    caption(f, "All three phones show the same list. Nothing is lost.", GRN, 22)
    band(f, [("#1 + eggs", BEN), ("#2 + milk", ANA)], "Every phone follows the same numbers, so every phone ends the same.")
    o["05-a-server-sets-the-order-3-every-phone-follows"] = f.svg()

    # ---- why offline wins
    f = Frame("Phones are offline often: on a plane, in a tunnel or a lift, on a weak signal", None, ["offline-is-normal"])
    f.y += 4
    for i, (iid, t, sub) in enumerate((("plane", "On a plane", "hours with no signal"), ("offline", "In a tunnel or a lift", "minutes with no signal"),
                                       ("weak-signal", "On a weak signal", "every answer comes late"))):
        x = 24 + i * 288
        f.add(D.panel(x, f.y, 270, 170, D.LIGHT, "#fff", sw=2))
        f.add(D.icon(iid, x + 135 - 40, f.y + 18, 54)[0])
        f.add(T(t, x + 135, f.y + 112, 22, INK, True, "middle") + T(sub, x + 135, f.y + 146, 20, GREY, True, "middle"))
    f.y += 186
    caption(f, "So a phone must edit first, and combine the changes later.", INK, 23)
    o["06-why-offline-wins-1-offline-is-normal"] = f.svg()
    return {f"{C2}/pictures/src/{k}.svg": v for k, v in o.items()}


# ---------------------------------------------------------------- chapter 03
def twice(step=None):
    """03.04 test 3. step: the 15-minute path draws it with its step number in the circle,
    and ends with Ana#1 still in Ana's outbox, so that its step 9 can send it again, late (as 10.10 tells it)."""
    f = Frame("Test 3: Ana's phone gets a signal again. Ben's \"got it\" never reached her, so her phone sends + milk Ana#1 a second time", step or 3, ["deltas"])
    f.y += 6
    f.y = D.decide(f, [("+ milk Ana#1, via Cara", ANA, None, "applied", GRN, "An id Ben's phone had not seen yet."),
                       ("+ milk Ana#1, from Ana", ANA, None, "ignored", GREY, "Ben's phone has seen Ana#1 already.")], card_w=300, res_w=130)
    f.y += 6
    s, h = D.phone(330, f.y, "Ben", ALL3, 240)
    f.add(s + D.tick(590, f.y + 100))
    f.y += h + 10
    caption(f, "Still one milk. Ben says \"got it\" again, but Ana's signal drops first. Ana#1 stays in her outbox." if step
            else "Still one milk. Ben says \"got it\" again, and now Ana gets it.", GRN, 22)
    return f.svg()


def ch03():
    db = ["deltas"]
    o = {"README-0-title": D.title_card("Chapter 03: Operations and ids", "Send only the change. Every card has an id.", ["deltas", "same-on-all"]),
         "01-every-action-is-a-delta-0-title": D.title_card("Every action is an operation", "An operation is a small card. It holds only the change.", db),
         "02-the-id-0-title": D.title_card("The id on every card", "Who made the card, and its number.", db),
         "03-apply-every-card-0-title": D.title_card("Apply every card", "Each phone applies every card it gets.", db),
         "04-three-tests-0-title": D.title_card("Three tests", "Another order, through Cara, the same card twice.", db),
         "05-the-promise-has-a-name-0-title": D.title_card("The promise has a name", "Same cards, same list, on every phone.", ["same-on-all"])}

    f = Frame("Each action makes one small card: Ana adds milk, Ben adds eggs, Ben deletes milk, Cara adds jam", None, db)
    rows = (("Ana", ANA, "Ana taps add milk.", MILK[0], False), ("Ben", BEN, "Ben taps add eggs.", EGGS[0], False),
            ("Ben", BEN, "Later, Ben sees milk. He taps the trash can.", DEL, True),
            ("Cara", CARA, "Cara taps add jam.", "+ jam Cara#1", False))
    for who, col, act, card, env in rows:
        rh = 112 if env else 70
        f.add(D.panel(24, f.y, f.w - 48, rh, col, "#fff", sw=3))
        f.add(D.icon(who.lower(), 36, f.y + 12, 46)[0])
        f.add(D.lines(act, 92, f.y + 6, 21, 250, col, True, 25)[0])
        x = 370
        if env:
            f.add(D.chip(x - 20, f.y + 8, "milk", GREY, 19)[0] + D.arrow(x + 15, f.y + 44, x + 15, f.y + 60, RED, 3))
            f.add(D.icon("trash", x - 8, f.y + 62, 44)[0])
            x += 70
        if env:
            f.add(D.arrow(x, f.y + 30, x + 30, f.y + 30))
            s, ew = D.icon("delete-card", x + 42, f.y + 10, 40)
            f.add(s + T("a delete card", x + 42 + ew + 12, f.y + 37, 20, BEN, True))
            f.add(D.chip(x - 6, f.y + 64, card, col, 19)[0])
        else:
            f.add(D.arrow(x, f.y + rh / 2, x + 30, f.y + rh / 2))
            f.add(D.chip(x + 42, f.y + rh / 2 - 17, card, col, 19)[0])
        f.y += rh + 12
    band(f, [MILK, EGGS, (DEL, BEN), ("+ jam Cara#1", CARA)], "Four actions, four small cards: four operations. No card holds the whole list.")
    o["01-every-action-is-a-delta-1-four-cards"] = f.svg()

    f = Frame("The card + milk Ana#1: the change, who made it, and her number", None, db)
    y = f.y + 20
    f.add(D.chip(300, y + 60, MILK[0], ANA, 30, 300)[0])
    f.add(D.arrow(230, y + 30, 330, y + 62, GREY, 3) + T("the change: add milk", 200, y + 14, 22, INK, True, "middle"))
    f.add(D.arrow(540, y + 30, 490, y + 62, GREY, 3) + T("who: Ana", 560, y + 14, 22, ANA, True, "middle"))
    f.add(D.arrow(640, y + 140, 570, y + 96, GREY, 3) + T("number: 1, her first card", 640, y + 166, 22, ANA, True, "middle"))
    f.y = y + 190
    f.add(T("Each person counts their own cards:", 24, f.y + 24, 22, INK, True))
    f.y += 40
    for who, col, ids in (("Ana", ANA, ["Ana#1", "Ana#2", "Ana#3"]), ("Ben", BEN, ["Ben#1", "Ben#2"]), ("Cara", CARA, ["Cara#1"])):
        f.add(D.icon(who.lower(), 40, f.y + 2, 32)[0])
        x = 100
        for t in ids:
            s, w = D.chip(x, f.y, t, col)
            f.add(s)
            x += w + 12
        f.y += 46
    f.y += 6
    f.add(T("A delete card has its own id too. It also names the card it removes:", 24, f.y + 24, 21, INK, True))
    f.y += 40
    s, ew = D.icon("delete-card", 40, f.y - 3, 40)
    cx = 40 + ew + 12
    s2, cw = D.chip(cx, f.y, DEL, BEN, 22)
    f.add(s + s2)
    x_id = cx + 15 + D.tw("delete milk ", 22) + D.tw("Ben#2", 22) / 2
    x_nm = cx + 15 + D.tw("delete milk Ben#2 (names ", 22) + D.tw("Ana#1", 22) / 2
    f.add(D.arrow(x_id, f.y + 76, x_id, f.y + 40, GREY, 3) + T("its own id: Ben#2", x_id + 20, f.y + 100, 21, BEN, True, "end"))
    f.add(D.arrow(x_nm, f.y + 76, x_nm, f.y + 40, GREY, 3) + T("the card it removes: Ana#1", x_nm - 30, f.y + 100, 21, ANA, True))
    f.y += 116
    band(f, [("id: Ana#1", ANA), ("id: Ben#2", BEN)], "The id is the name and the number together: a unique tag. Papers call it a dot. No two cards share an id.")
    o["02-the-id-1-who-and-number"] = f.svg()

    f = Frame("The signal is back. Ana's outbox holds + milk Ana#1. Ben's outbox holds + eggs Ben#1", 1, db)
    h, xs = place_row(f, [("Ana", [("bread", N), ("milk", H)], False, [MILK]), ("Ben", [("bread", N), ("eggs", H)], False, [EGGS]),
                          ("Cara", [("bread", N)], False, [])], f.y)
    f.y += h + 10
    band(f, [MILK, EGGS], "Two cards. Each is waiting to go to the other two phones.")
    o["03-apply-every-card-1-who-has-what"] = f.svg()

    f = Frame("The cards travel. Each phone applies every card it did not have", 2, db)
    f.y += 6
    for who, cards, res in (("Ana", [EGGS], "adds eggs"), ("Ben", [MILK], "adds milk"), ("Cara", [MILK, EGGS], "adds both")):
        col = D.PEOPLE[who]
        f.add(D.icon(who.lower(), 24, f.y, 40)[0] + T(who + " gets", 76, f.y + 28, 22, col, True))
        x = 214
        for t, c in cards:
            s, w = D.chip(x, f.y + 4, t, c)
            f.add(s)
            x += w + 10
        f.add(D.arrow(x + 4, f.y + 21, x + 40, f.y + 21) + D.chip(x + 52, f.y + 4, res, GRN)[0])
        f.y += 60
    band(f, [MILK, EGGS], "A phone applies a card by doing what the card says. Then it says \"got it\": an acknowledgement (ack).")
    o["03-apply-every-card-2-cards-travel"] = f.svg()

    f = Frame("All three phones show bread, milk and eggs. They hold the same two cards", 3, db)
    h = D.phones_row(f, [(p, ALL3) for p in ("Ana", "Ben", "Cara")], f.y, 220, 70, holds_cards=[[MILK, EGGS]] * 3)
    f.y += h + 10
    caption(f, "Same cards, same list. Nothing is lost.", GRN, 24)
    o["03-apply-every-card-3-the-end"] = f.svg()

    # ---- three tests
    f = Frame("Test 1: Ana's phone applies milk, then eggs. Ben's phone applies eggs, then milk", 1, db)
    pw = 420
    for i, (who, order) in enumerate((("Ana", [MILK, EGGS]), ("Ben", [EGGS, MILK]))):
        x = 20 + i * (pw + 20)
        col = D.PEOPLE[who]
        f.add(D.panel(x, f.y, pw, 426, col, "#fff", sw=3))
        f.add(T(who + "'s phone applies", x + pw / 2, f.y + 34, 23, col, True, "middle"))
        for k, (t, c) in enumerate(order):
            yy = f.y + 56 + k * 52
            f.add(D.panel(x + 14, yy - 4, pw - 28, 46, AMB, "#fff6e0", sw=2, rx=10))
            f.add(T(("first" if k == 0 else "then"), x + 30, yy + 25, 21, AMB_TXT, True) + D.chip(x + 110, yy + 2, t, c)[0])
        f.add(D.arrow(x + pw / 2, f.y + 168, x + pw / 2, f.y + 196, GREY, 4))
        f.add(D.phone(x + (pw - 240) / 2, f.y + 206, who, ALL3, 240)[0])
    f.y += 438
    caption(f, "The order differs (yellow rows). The list is the same.", GRN, 22)
    o["04-three-tests-1-another-order"] = f.svg()

    def people(f, y, off):
        for nm, cx, cy in (("Ana", 110, y + 60), ("Cara", 450, y + 190), ("Ben", 790, y + 60)):
            f.add(D.icon(nm.lower(), cx - 25, cy - 50, 50)[0] + T(nm, cx, cy + 32, 22, D.PEOPLE[nm], True, "middle"))
            if nm == off:
                f.add(D.use("offline", cx + 34, cy - 50, 40, 40) + T("no signal", cx, cy + 58, 20, RED, True, "middle"))

    def lost(f, x1, x2, yy, label):
        f.add(f'<line x1="{x1}" y1="{yy}" x2="{x2}" y2="{yy}" stroke="{GREY}" stroke-width="4" stroke-dasharray="10 8"/>')
        f.add(D.cross((x1 + x2) / 2 - 15, yy - 16) + T(label, (x1 + x2) / 2, yy - 26, 20, RED, True, "middle"))

    def got_it(f, x, yy):
        f.add(D.chip(x, yy, "got it", GRN, 19)[0])

    f = Frame("Test 2, step 1: Ben is still in the tunnel, with no signal. Ana's card reaches Cara, but not Ben", "2.1", db)
    y = f.y + 30
    people(f, y, "Ben")
    lost(f, 160, 740, y + 40, "does not arrive: Ben has no signal")
    f.add(D.arrow(150, y + 90, 400, y + 180, GREY))
    f.add(D.chip(80, y + 150, MILK[0], ANA)[0])
    f.add(D.arrow(390, y + 150, 170, y + 80, GRN, 3))
    got_it(f, 290, y + 92)
    f.y = y + 260
    caption(f, "Cara's phone applies the card and says \"got it\". Ana's phone gets that \"got it\", because Ana has a signal.", INK, 21)
    caption(f, "Ben has not said \"got it\", so the card stays in Ana's outbox and in Cara's outbox, waiting for Ben.", ANA, 21)
    band(f, [(MILK[0], ANA)], "No signal: Ben's phone cannot send, and nobody can send to it.")
    o["04-three-tests-2-through-cara-1-cara-gets-it"] = f.svg()

    f = Frame("Test 2, step 2: Ana's phone loses its signal. Ben's phone gets a signal. Cara's phone sends the card on to Ben", "2.2", db)
    y = f.y + 56
    people(f, y, "Ana")
    f.add(D.arrow(500, y + 180, 750, y + 90, GREY))
    f.add(D.chip(560, y + 160, MILK[0], ANA)[0])
    f.add(D.arrow(740, y + 50, 520, y + 150, GRN, 3))
    got_it(f, 560, y + 74)
    lost(f, 160, 740, y + 2, "\"got it\" does not reach Ana: she has no signal")
    f.y = y + 250
    s, h = D.phone(330, f.y, "Ben", ALL3, 240)
    f.add(s)
    f.y += h + 10
    band(f, [(MILK[0] + ", via Cara", ANA)], "The same card, the same id, whatever way it came. Ben's \"got it\" reached Cara, so it leaves her outbox.")
    o["04-three-tests-2-through-cara-2-cara-sends-it-on"] = f.svg()

    o["04-three-tests-3-twice"] = twice()

    f = Frame("Three phones, the same cards, the same list. This promise is called convergence", None, ["same-on-all"])
    h = D.phones_row(f, [(p, ALL3) for p in ("Ana", "Ben", "Cara")], f.y, 220, 70, holds_cards=[[MILK, EGGS]] * 3)
    f.y += h + 14
    f.add(D.panel(120, f.y, 660, 64, GRN, "#e9f7ec", sw=3) + D.icon("same-on-all", 140, f.y + 12, 40)[0])
    f.add(T("convergence: same cards, same list", 470, f.y + 41, 25, GRN, True, "middle"))
    f.y += 76
    o["05-the-promise-has-a-name-1-convergence"] = f.svg()
    return {f"{C3}/pictures/src/{k}.svg": v for k, v in o.items()}


def scenes():
    out = {}
    for fn in (ch01, ch02, ch03):
        out.update(fn())
    return out


if __name__ == "__main__":
    import build
    root = build.default_root()
    w = 0
    for rel, text in scenes().items():
        path = os.path.join(root, rel)
        if os.path.exists(path) and build._read(path) == text:
            continue
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)
        w += 1
    print(f"wrote {w} scene(s) of {len(scenes())}")
