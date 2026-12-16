"""Scenes of chapter 10 (Set), pages 01 to 08: one picture per frame.

The story: Ana, Ben and Cara share one shopping list ("bread"). Times: Ana 6:00, Ben 7:00, Cara 8:00.
Ids mean one card on every page: Ana#1 Ana's first milk, Ben#1 Ben's eggs, Ana#2 Ana's second milk, Cara#1 jam.
Every card has its own id, also a delete card: Ben#2 is Ben's delete of milk.
Later cards go on counting: Ana#3 and Ben#3 add Dan, Ana#4 deletes Dan;
Cara#2 and Ben#4 add butter, Ana#5 deletes butter (page 08). Cara has no other card on the clash day: Cara#1 is her jam.
A delete card is written "delete milk Ben#2 (names Ana#1)": its own id, then the ids of the cards it removes.
scenes() returns {name: svg text}; tools/make_scenes.py writes them to 3-the-structures/10-set/pictures/src/.
"""
from components import draw as D
from components.draw import ANA, BEN, CARA, GRN, RED, GREY, INK, AMB, AMB_TXT, T, Frame

FOLDER = "3-the-structures/10-set"
N, H, G, X, Dd, HIDR = "n", "h", "g", "x", "d", "t"
START = [("bread", N), ("milk", N), ("eggs", N)]
DEL = "delete milk Ben#2 (names Ana#1)"
A2, B1, C1 = ("+ milk Ana#2", ANA, "6:00"), (DEL, BEN, "7:00"), ("+ jam Cara#1", CARA, "8:00")
BASE = [("+ milk Ana#1", ANA), ("+ eggs Ben#1", BEN)]
JAM = ("+ jam Cara#1", CARA, "8:00", "kept", GRN, "Nobody deleted jam. There is no clash.")


def caption(f, s, col=INK, px=22, x=24, bold=True, anchor=None):
    w = f.w - 48
    if anchor == "middle":
        x = f.w / 2
    s2, h = D.lines(s, x, f.y, px, w, col, bold, anchor=anchor)
    f.add(s2)
    f.y += h + 10


def title(f, s, n=None, col=INK):
    """A sub-heading inside a frame, with an optional step number."""
    x = 24
    if n:
        f.add(f'<circle cx="38" cy="{f.y+14}" r="14" fill="{INK}"/>' + T(str(n), 38, f.y + 21, 18, "#fff", True, "middle"))
        x = 62
    f.add(T(s, x, f.y + 22, 22, col, True))
    f.y += 40


def band(f, cards, text=None):
    s, h = D.strip(16, f.y, f.w - 32, cards, text)
    f.add(s)
    f.y += h + 8


def kept_lost(f, kept, lost, lost_label="Lost:"):
    x = 24
    if kept:
        f.add(T("Kept:", x, f.y + 25, 22, GRN, True))
        x += 74
        for k in kept:
            s, w = D.chip(x, f.y, k, GRN)
            f.add(s)
            x += w + 10
        x += 20
    if lost:
        f.add(T(lost_label, x, f.y + 25, 22, RED, True))
        x += D.tw(lost_label, 22) + 14
        for k in lost:
            s, w = D.chip(x, f.y, k, RED)
            f.add(s)
            x += w + 10
    f.y += 48


# ---------------------------------------------------------------- 01 The setup
def p01():
    o = {"01-the-setup-0-title": D.title_card("The setup", "Three people share one shopping list. Their phones go offline.", ["the-setup"])}
    f = Frame("Ana, Ben and Cara each have the list on their phone: bread", 1, ["the-setup"])
    y0 = f.y
    f.y += D.phones_row(f, [("Ana", [("bread", N)]), ("Ben", [("bread", N)]), ("Cara", [("bread", N)])], f.y, 220, 60) + 8
    for x in (310, 590):
        f.add(D.arrow(x - 26, y0 + 66, x + 26, y0 + 66, GRN, 4))
    caption(f, "all connected", GRN, anchor="middle")
    band(f, [("list: bread", ANA), ("list: bread", BEN), ("list: bread", CARA)], "Each phone keeps its own copy of the list.")
    o["01-the-setup-1-one-list"] = f.svg()

    f = Frame("Ana is on a plane, Ben is in a tunnel: both phones are offline", 2, ["the-setup"])
    f.add(D.use("plane", 70, f.y, 90, 46) + T("on a plane", 170, f.y + 32, 22, GREY, True))
    f.add(D.use("offline", 560, f.y - 4, 60, 50) + T("in a tunnel", 630, f.y + 32, 22, GREY, True))
    f.y += 60
    f.y += D.phones_row(f, [("Ana", [("bread", N)]), ("Ben", [("bread", N)])], f.y, 240, 220, offline=True) + 10
    f.add(D.use("offline", 412, f.y - 150, 76, 64) + T("no contact", 450, f.y - 60, 22, RED, True, "middle"))
    band(f, [("outbox: empty", ANA), ("outbox: empty", BEN)], "A change waits in its phone's outbox until the signal comes back.")
    o["01-the-setup-2-offline"] = f.svg()

    f = Frame("Ana adds milk. Ben adds eggs. Each phone now shows a different list", 3, ["the-setup"])
    f.y += D.phones_row(f, [("Ana", [("bread", N), ("milk", H)]), ("Ben", [("bread", N), ("eggs", H)])], f.y, 240, 220,
                        offline=True, notes=["Ana adds milk", "Ben adds eggs"]) + 6
    f.add(T("different", 450, f.y - 170, 26, RED, True, "middle") + T("lists", 450, f.y - 138, 26, RED, True, "middle"))
    band(f, [("outbox: + milk", ANA), ("outbox: + eggs", BEN)], "Each change waits in the outbox of its own phone.")
    o["01-the-setup-3-two-edits"] = f.svg()

    f = Frame("The signal comes back. What should all three phones show?", 4, ["the-setup"])
    rows = [("bread", N), ("?", "q"), ("?", "q")]
    f.y += D.phones_row(f, [("Ana", rows), ("Ben", rows), ("Cara", rows)], f.y, 220, 60) + 16
    f.add(D.panel(120, f.y, 660, 60, AMB, "#fff6e0", dash=True))
    f.add(T("What should all three phones show?", 450, f.y + 40, 26, AMB_TXT, True, "middle"))
    f.y += 76
    band(f, [("Ana's outbox: + milk", ANA), ("Ben's outbox: + eggs", BEN)], "No phone has seen the other phone's change yet.")
    o["01-the-setup-4-the-guess"] = f.svg()
    return o


# ---------------------------------------------------------------- 02 All the options
TREE = [
    (0, "set-list", "1  Send the whole list", "Each phone sends its whole list. Then one of two things:"),
    (1, "newest-whole-wins", "1a  Newest whole list wins", "The newest list replaces the others."),
    (1, "merge-whole", "1b  Merge the whole lists", "Keep every item of every list. Nothing is replaced."),
    (0, "server", "2  Ask the server", "One computer in the middle, the server, settles it:"),
    (1, "lock", "2a  A lock", "Ask the server first. Edit only after a yes."),
    (1, "server", "2b  A server sets the order", "The server numbers every change. Every phone follows."),
    (0, "operation-card", "3  Operations", "Send only the change. If two operations clash, a clash rule decides:"),
    (1, "add-wins", "Add wins", "A delete removes only what its writer saw."),
    (1, "remove-wins", "Remove wins", "A delete also removes adds made without knowing about it."),
    (1, "last-writer-wins", "Last writer wins", "For each item, the later change stays."),
    (1, "only-grows", "Or a set that only grows: no clash", "Nobody can delete, so no clash rule is needed."),
]


def p02():
    o = {"02-all-the-options-0-title": D.title_card("All the options", "Every way a team could solve it, as one tree.", ["all-the-options"])}
    f = Frame("The tree of every option: three ways to share an edit, with two kinds of way 1, and under operations three clash rules and a set with no clash", None, ["all-the-options"])
    f.y += 6
    f.add(T("How can three phones share an edit?", 24, f.y + 24, 24, INK, True))
    f.y += 44
    top_y = []
    prev_lvl, prev_ly = 0, 0
    for lvl, iid, name, line in TREE:
        x = 52 + lvl * 64
        rowh = 74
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
    o["02-all-the-options-1-the-tree"] = f.svg()

    def tiles(name, title_, items):
        f = Frame(title_, None, [])
        f.y = 16
        tw_, th = 420, 250
        for i, (bid, draw, line) in enumerate(items):
            x, y = 20 + (i % 2) * (tw_ + 20), f.y + (i // 2) * (th + 18)
            w_ = 2 * tw_ + 20 if (len(items) % 2 and i == len(items) - 1) else tw_
            f.add(D.panel(x, y, w_, th, D.LIGHT, "#fff", sw=2))
            f.add(D.badge(bid, x + 14, y + 14, 19)[0])
            f.add(draw(x + 20, y + 72))
            f.add(D.lines(line, x + 20, y + th - 84, 20, w_ - 40, INK, True, 25)[0])
        f.y += ((len(items) + 1) // 2) * (th + 18) - 18
        o[name] = f.svg()

    def whole(x, y):
        a, wa = D.tchip(x, y, "bread, milk", ANA, "6:00")
        b, wb = D.tchip(x, y + 42, "bread, eggs", BEN, "7:00")
        return a + b + D.cross(x + wa + 16, y + 4, RED, 0.8) + D.tick(x + wb + 14, y + 62, GRN, 0.9)

    def lock(x, y):
        return D.phone(x, y - 6, "Ana", [("+ add milk", Dd)], 220, title="Ana's phone")[0] + T("waiting ...", x + 240, y + 70, 22, RED, True)

    def server(x, y):
        s = D.chip(x, y, "#1 + milk", ANA)[0] + D.chip(x, y + 42, "#2 + eggs", BEN)[0]
        return s + D.arrow(x + 150, y + 38, x + 200, y + 38) + D.icon("server", x + 214, y + 12, 40)[0]

    def deltas(x, y):
        return D.chip(x, y, "+ milk Ana#1", ANA)[0] + D.chip(x, y + 42, "+ eggs Ben#1", BEN)[0] + T("only the change", x + 224, y + 50, 20, GREY, True)

    def merged(x, y):
        a, wa = D.chip(x, y, "bread, milk", ANA)
        b, wb = D.chip(x + wa + 40, y, "bread, eggs", BEN)
        m = D.chip(x + 40, y + 46, "bread, milk, eggs", GRN)[0]
        return a + T("+", x + wa + 12, y + 26, 26, INK, True) + b + T("=", x + 8, y + 72, 26, INK, True) + m

    tiles("02-all-the-options-2-three-ways", "The three ways to share, each with a tiny picture of its effect", [
        ("newest-whole-wins", whole, "1a. The later whole list replaces the other. Milk is lost."),
        ("merge-whole", merged, "1b. The whole lists are merged. Milk and eggs both stay."),
        ("lock", lock, "2a. No answer from the server, so no edit while offline."),
        ("server-order", server, "2b. The server numbers the changes. It needs a signal."),
        ("deltas", deltas, "3. Only the changes travel. A clash rule settles a clash."),
    ])

    def tie(res):
        def d(x, y):
            s = D.icon("trash", x, y, 50)[0] + D.chip(x + 60, y + 8, "milk", GRN if res else RED)[0]
            s += (D.tick(x + 150, y + 22) if res else D.cross(x + 148, y + 10))
            return s + T("milk stays" if res else "milk is gone", x + 200, y + 34, 22, GRN if res else RED, True)
        return d

    def lww(x, y):
        a, wa = D.tchip(x, y, "+ milk", ANA, "6:00")
        b, wb = D.tchip(x, y + 42, "delete milk", BEN, "7:00")
        return a + b + T("later wins", x + wb + 14, y + 66, 21, GRN, True)

    def grows(x, y):
        return D.icon("trash", x, y, 50)[0] + D.cross(x + 4, y + 8, RED, 1.2) + T("no delete button", x + 64, y + 34, 22, RED, True)

    tiles("02-all-the-options-3-clash-rules", "Under operations: the three clash rules, each with a tiny picture of its effect, and a set with no clash", [
        ("deltas--add-wins", tie(True), "Ana adds milk again, and Ben deletes milk. The milk stays."),
        ("deltas--remove-wins", tie(False), "Ana adds milk again, and Ben deletes milk. The milk goes."),
        ("deltas--last-writer-wins", lww, "Two changes on milk: the one with the later time stays."),
        ("deltas--only-grows", grows, "No clash rule: nobody can delete, so nothing clashes. Everything added stays."),
    ])
    return o


# ---------------------------------------------------------------- 03 The first ideas
def p03():
    o = {"03-the-first-ideas-0-title": D.title_card("The first ideas", "Send the whole list, or ask a server for a lock.", ["newest-whole-wins", "lock"])}
    nb = ["newest-whole-wins"]
    f = Frame("Ana's phone shows bread and milk. Ben's phone shows bread and eggs", 1, nb)
    f.y += D.phones_row(f, [("Ana", [("bread", N), ("milk", H)]), ("Ben", [("bread", N), ("eggs", H)])], f.y, 240, 220) + 10
    band(f, [("whole list: bread, milk", ANA, "6:00"), ("whole list: bread, eggs", BEN, "7:00")],
         "Each phone keeps its whole list, with the time it was saved.")
    o["03-the-first-ideas-1-who-has-what"] = f.svg()

    f = Frame("Each phone sends its whole list to the other phone", 2, nb)
    y = f.y
    f.y += D.phones_row(f, [("Ana", [("bread", N), ("milk", N)]), ("Ben", [("bread", N), ("eggs", N)])], f.y, 200, 300) + 10
    f.add(D.arrow(310, y + 58, 590, y + 58, GREY) + D.tchip(330, y + 12, "bread, milk", ANA, "6:00")[0])
    f.add(D.arrow(590, y + 92, 310, y + 92, GREY) + D.tchip(330, y + 102, "bread, eggs", BEN, "7:00")[0])
    band(f, [("sends: bread, milk", ANA, "6:00"), ("sends: bread, eggs", BEN, "7:00")], "The whole list travels, not only the change.")
    o["03-the-first-ideas-2-lists-travel"] = f.svg()

    f = Frame("Each phone compares the two times: 7:00 is later, so Ben's list wins", 3, nb)
    s, h = D.timeline(24, f.y, f.w - 48, 5, 8, [("Ana", ANA, 6), ("Ben", BEN, 7)])
    f.add(s)
    f.y += h + 10
    f.y = D.decide(f, [("Ana's whole list", ANA, "6:00", "thrown away", RED, "6:00 is earlier. The whole list goes, milk too."),
                       ("Ben's whole list", BEN, "7:00", "kept", GRN, "7:00 is later. This list replaces the other one.")], card_w=270, res_w=150)
    band(f, [("kept: bread, eggs", BEN, "7:00"), ("thrown away: bread, milk", ANA, "6:00")])
    o["03-the-first-ideas-3-compare-times"] = f.svg()

    f = Frame("Both phones show bread and eggs. Milk is gone, and nobody is told", 4, nb)
    end = [("bread", N), ("eggs", N), ("milk", G)]
    f.y += D.phones_row(f, [("Ana", end), ("Ben", end)], f.y, 240, 220) + 12
    f.add(D.tick(430, f.y - 150) + T("same", 450, f.y - 90, 24, GRN, True, "middle"))
    caption(f, "Milk is gone. Nobody is told.", RED, 26, anchor="middle")
    band(f, [("both hold: bread, eggs", BEN, "7:00")], "The older list is thrown away, and Ana's milk goes with it.")
    o["03-the-first-ideas-4-milk-is-gone"] = f.svg()

    lb = ["lock"]
    f = Frame("Ana is on a plane. She taps add milk. The button turns grey and spins", 1, lb)
    f.add(D.use("plane", 40, f.y, 90, 46) + T("on a plane", 140, f.y + 32, 22, GREY, True))
    f.y += 60
    s, h = D.phone(40, f.y, "Ana", [("bread", N), ("+ add milk", Dd)], 260, offline=True)
    f.add(s)
    f.add(D.lines("Before Ana may edit, her phone must ask the server: may I edit?", 340, f.y + 20, 22, 520, INK, True)[0])
    f.y += h + 12
    band(f, [("waiting: may I edit?", ANA)], "With a lock, a phone asks first and edits only after a yes.")
    o["03-the-first-ideas-5-ana-taps"] = f.svg()

    f = Frame("Ana's question never reaches the server, so no answer comes back", 2, lb)
    y = f.y + 10
    s, h = D.phone(24, y, "Ana", [("bread", N), ("+ add milk", Dd)], 240, offline=True)
    f.add(s)
    f.add(D.chip(290, y + 50, "may I edit?", ANA, 21)[0])
    f.add(f'<line x1="300" y1="{y+110}" x2="560" y2="{y+110}" stroke="{GREY}" stroke-width="4" stroke-dasharray="10 8"/>')
    f.add(D.use("offline", 400, y + 120, 76, 64) + T("never arrives", 438, y + 214, 22, RED, True, "middle"))
    f.add(D.icon("server", 640, y + 60, 54)[0] + D.icon("lock", 650, y + 140, 40)[0] + T("the server", 710, y + 220, 22, GREY, True, "middle"))
    f.y = y + max(h, 230) + 12
    band(f, [("asked: may I edit?", ANA), ("no answer", RED)], "A lock needs a round trip: ask, then wait for the reply.")
    o["03-the-first-ideas-6-no-answer"] = f.svg()

    f = Frame("Phones are offline often: on a plane, in a lift, far away from the server", 3, lb)
    for i, (iid, t) in enumerate((("plane", "On a plane"), ("weak-signal", "Weak signal in a lift"), ("server", "A slow answer from far away"))):
        y = f.y + i * 76
        f.add(D.panel(24, y, 560, 64, D.LIGHT, "#fff", sw=2))
        f.add(D.icon(iid, 40, y + 12, 40)[0] + T(t, 150, y + 41, 23, INK, True))
    f.add(D.lines("Each time, the lock gives no answer, so nobody can edit.", 610, f.y + 20, 22, 270, RED, True)[0])
    f.y += 3 * 76 + 6
    band(f, [("waiting ...", GREY), ("cannot edit", RED)], "A lock never clashes. But nobody can work offline.")
    o["03-the-first-ideas-7-offline-is-normal"] = f.svg()
    return o


# ---------------------------------------------------------------- 04 Deltas and arrival
def p04():
    o = {"04-deltas-and-arrival-0-title": D.title_card("Operations: send only the change", "An operation is a small card. It says only what one person did.", ["deltas"]),
         "04-deltas-and-arrival-0-title-arrival": D.title_card("Arrival: three tests", "Do the phones agree if cards come in another order, by another way, or twice?", ["deltas"])}
    db = ["deltas"]
    f = Frame("Every action becomes a small card: add milk, add eggs, and later delete milk", 1, db)
    for who, col, act, card, env in (("Ana", ANA, "Ana adds milk.", "+ milk Ana#1", False), ("Ben", BEN, "Ben adds eggs.", "+ eggs Ben#1", False),
                                     ("Ben", BEN, "Later, Ben deletes milk.", DEL, True)):
        rh = 108 if env else 64
        f.add(D.panel(24, f.y, f.w - 48, rh, col, "#fff", sw=3))
        f.add(D.icon(who.lower(), 40, f.y + 8, 46)[0] + T(act, 90, f.y + 40, 22, col, True))
        f.add(D.arrow(396, f.y + 32, 440, f.y + 32))
        if env:
            f.add(D.icon("delete-card", 452, f.y + 10, 44)[0] + T("a delete card", 528, f.y + 40, 21, col, True))
            f.add(D.chip(396, f.y + 62, card, col, 21)[0])
        else:
            f.add(D.chip(456, f.y + 15, card, col, 21)[0])
        f.y += rh + 12
    band(f, [("+ milk Ana#1", ANA), ("+ eggs Ben#1", BEN), (DEL, BEN)],
         "Later, milk Ana#1 is on Ben's list too, and he deletes it. The delete card has its own id, Ben#2, and names the card it removes.")
    o["04-deltas-and-arrival-1-every-action"] = f.svg()

    f = Frame("The card + milk Ana#1: the change, who made it, and her number", 2, db)
    y = f.y + 20
    f.add(D.chip(300, y + 60, "+ milk Ana#1", ANA, 30, 300)[0])
    for x2, x1, ty, t, col in ((330, 230, y + 10, "the change: add milk", INK), (480, 540, y + 10, "who: Ana", ANA),
                               (560, 640, y + 170, "her number: 1, her first card", ANA)):
        f.add(D.arrow(x1, ty + 16 if ty < y + 60 else ty - 30, x2, y + 62 if ty < y + 60 else y + 92, GREY, 3))
        f.add(T(t, x1, ty + 4 if ty < y + 60 else ty, 22, col, True, "middle"))
    f.y = y + 196
    band(f, [("id: Ana#1", ANA)], "The id says who made the card and its number. No two cards share an id.")
    o["04-deltas-and-arrival-2-the-id"] = f.svg()

    f = Frame("Each phone applies both cards. Both show bread, milk and eggs", 3, db)
    y = f.y
    D.phones_row(f, [("Ana", [("bread", N), ("milk", H)]), ("Ben", [("bread", N), ("eggs", H)])], y, 200, 300)
    f.add(D.arrow(310, y + 60, 590, y + 60, GREY) + D.chip(350, y + 14, "+ milk Ana#1", ANA)[0])
    f.add(D.arrow(590, y + 110, 310, y + 110, GREY) + D.chip(350, y + 120, "+ eggs Ben#1", BEN)[0])
    f.y = y + D.phone_h(2) + 14
    f.add(D.arrow(450, f.y, 450, f.y + 36, GREY, 4) + T("each phone applies both cards", 470, f.y + 26, 21, GREY, True))
    f.y += 46
    end = [("bread", N), ("milk", N), ("eggs", N)]
    f.y += D.phones_row(f, [("Ana", end), ("Ben", end)], f.y, 200, 300) + 6
    f.add(D.tick(430, f.y - 120))
    caption(f, "Nothing is lost.", GRN, 24, anchor="middle")
    band(f, [("both hold: + milk Ana#1, + eggs Ben#1", GRN)], "Same cards, same list.")
    o["04-deltas-and-arrival-3-apply-every-card"] = f.svg()

    def got(f, who, cards, y):
        f.add(T(who + "'s phone gets:", 40, y - 14, 22, D.PEOPLE[who], True))
        x = 40
        for i, (t, c) in enumerate(cards):
            if i:
                f.add(T("then", x, y + 25, 21, GREY, True))
                x += 60
            s, w = D.chip(x, y, t, c)
            f.add(s)
            x += w + 14
        f.add(D.arrow(x + 4, y + 17, x + 44, y + 17) + D.phone(x + 56, y - 40, who, end, 180)[0])

    f = Frame("Test 1: the same cards arrive in another order. The list comes out the same", 4, db)
    y = f.y
    got(f, "Ana", [("+ milk Ana#1", ANA), ("+ eggs Ben#1", BEN)], y + 70)
    got(f, "Ben", [("+ eggs Ben#1", BEN), ("+ milk Ana#1", ANA)], y + 70 + 200)
    f.y = y + 440
    band(f, [("order: milk, eggs", ANA), ("order: eggs, milk", BEN)], "A phone keeps cards, not their order.")
    o["04-deltas-and-arrival-4-another-order"] = f.svg()

    def people(f, y, off):
        for nm, cx, cy in (("Ana", 110, y + 60), ("Cara", 450, y + 190), ("Ben", 790, y + 60)):
            f.add(D.icon(nm.lower(), cx - 25, cy - 50, 50)[0] + T(nm, cx, cy + 32, 22, D.PEOPLE[nm], True, "middle"))
            if nm == off:
                f.add(D.use("offline", cx + 34, cy - 50, 40, 40) + T("no signal", cx, cy + 58, 20, RED, True, "middle"))

    def lost(f, x1, x2, yy, label):
        f.add(f'<line x1="{x1}" y1="{yy}" x2="{x2}" y2="{yy}" stroke="{GREY}" stroke-width="4" stroke-dasharray="10 8"/>')
        f.add(D.cross((x1 + x2) / 2 - 15, yy - 16) + T(label, (x1 + x2) / 2, yy - 26, 20, RED, True, "middle"))

    milk = "+ milk Ana#1"
    f = Frame("Test 2: Ana's card goes through Cara to Ben. Ben's list is the same", 5, db)
    title(f, "Ben has no signal. Ana's card reaches only Cara", 1)
    y = f.y + 30
    people(f, y, "Ben")
    lost(f, 160, 740, y + 40, "does not arrive: Ben has no signal")
    f.add(D.arrow(150, y + 90, 400, y + 180, GREY) + D.chip(80, y + 150, milk, ANA)[0])
    f.add(D.arrow(390, y + 150, 170, y + 80, GRN, 3) + D.chip(290, y + 92, "got it", GRN, 19)[0])
    f.y = y + 260
    caption(f, "Cara says \"got it\" to Ana. Ben has not, so Ana#1 stays in Ana's outbox and in Cara's.", INK, 21)
    f.add(f'<line x1="24" y1="{f.y}" x2="{f.w-24}" y2="{f.y}" stroke="{D.LIGHT}" stroke-width="3" stroke-dasharray="8 6"/>')
    f.y += 14
    title(f, "Ana loses her signal. Ben gets one. Cara sends the card on", 2)
    y = f.y + 56
    people(f, y, "Ana")
    f.add(D.arrow(500, y + 180, 750, y + 90, GREY) + D.chip(560, y + 160, milk, ANA)[0])
    f.add(D.arrow(740, y + 50, 520, y + 150, GRN, 3) + D.chip(560, y + 74, "got it", GRN, 19)[0])
    lost(f, 160, 740, y + 2, "\"got it\" does not reach Ana: she has no signal")
    f.y = y + 250
    s, h = D.phone(330, f.y, "Ben", end, 240)
    f.add(s)
    f.y += h + 10
    band(f, [(milk + ", via Cara", CARA)], "The same card, whatever way it came. It leaves Cara's outbox. It stays in Ana's: she never got Ben's \"got it\".")
    o["04-deltas-and-arrival-5-through-cara"] = f.svg()

    f = Frame("Test 3: Ana's signal comes back. Her outbox sends + milk Ana#1 to Ben a second time", 6, db)
    f.y += 6
    caption(f, "Ana's signal is back. Ana#1 is still in her outbox, so it goes to Ben a second time.", ANA, 21)
    f.y += 8
    f.y = D.decide(f, [(milk + ", via Cara", ANA, None, "applied", GRN, "Test 2. An id Ben's phone had not seen yet."),
                       (milk + ", from Ana", ANA, None, "ignored", GREY, "Ben's phone holds Ana#1 already.")], card_w=300, res_w=130)
    f.y += 6
    s, h = D.phone(330, f.y, "Ben", end, 240)
    f.add(s + D.tick(590, f.y + 100))
    f.y += h + 10
    caption(f, "Still one milk. Ben says \"got it\" again. Now Ana has a signal, so she gets it.", GRN, 22)
    band(f, [("Ana#1", ANA), ("Ana#1 again: ignored", GREY)], "One id, one card. The card now leaves Ana's outbox.")
    o["04-deltas-and-arrival-6-twice"] = f.svg()
    return o


# ---------------------------------------------------------------- 05 The clash
def p05():
    o = {"05-the-clash-0-title": D.title_card("The clash", "Two changes to the same item: milk. One adds it, one deletes it.", ["the-clash"])}
    cb = ["the-clash"]
    f = Frame("All three phones show bread, milk and eggs", 1, cb)
    f.y += D.phones_row(f, [("Ana", START), ("Ben", START), ("Cara", START)], f.y, 250, 40,
                        holds_cards=[BASE] * 3) + 10
    band(f, BASE, "Every phone holds the same two cards. Bread was on the list from the start. Then all three phones go offline.")
    o["05-the-clash-1-who-has-what"] = f.svg()

    f = Frame("Ana plans a cake and needs more milk. She adds milk again. Her screen still shows one milk", 2, cb)
    y = f.y
    s, h = D.phone(40, y, "Ana", [("bread", N), ("milk", N), ("eggs", N)], 250, offline=True)
    f.add(s)
    s2, h2 = D.holds(40, y + h + 10, 250, BASE + [("+ milk Ana#2", ANA)])
    f.add(s2)
    f.add(D.tchip(330, y + 20, "+ milk Ana#2", ANA, "6:00")[0])
    f.add(D.lines("Milk is on the list already, but the cake needs more. In a set, a thing is in the list or not, so she sees one milk row.",
                  330, y + 70, 22, 540, INK, True)[0])
    f.add(D.lines("Behind the row, her phone now holds two cards for milk.", 330, y + 250, 22, 540, CARA, True)[0])
    f.y = y + h + h2 + 22
    band(f, [A2], "A new card with a new id: Ana#2.")
    o["05-the-clash-2-ana-adds-again"] = f.svg()

    f = Frame("Ben buys the milk he sees on the list. He taps the trash can on milk", 3, cb)
    y = f.y
    f.add(T("before", 160, y + 20, 21, GREY, True, "middle") + T("after", 740, y + 20, 21, GREY, True, "middle"))
    y += 30
    s, h = D.phone(40, y, "Ben", [("bread", N), ("milk", X), ("eggs", N)], 240, offline=True)
    f.add(s)
    f.add(D.chip(330, y + 20, "milk", GREY)[0] + D.arrow(370, y + 58, 410, y + 92, RED, 4) + D.icon("trash", 400, y + 90, 76)[0])
    f.add(D.arrow(500, y + 130, 600, y + 130, RED, 4))
    f.add(D.phone(620, y, "Ben", [("bread", N), ("eggs", N)], 240, offline=True)[0])
    f.add(T("Ben taps the trash can on milk", 450, y + h + 30, 22, RED, True, "middle"))
    f.y = y + h + 50
    f.add(D.icon("delete-card", 150, f.y, 44)[0] + D.tchip(220, f.y + 6, DEL, BEN, "7:00")[0])
    f.add(T("names only the card he saw", 220, f.y + 70, 21, BEN, True))
    f.y += 90
    band(f, [B1], "Ben never saw Ana#2. His delete card cannot name it.")
    o["05-the-clash-3-ben-deletes"] = f.svg()

    f = Frame("Cara adds jam. Now the three phones show three different lists", 4, cb)
    f.y += D.phones_row(f, [("Ana", START), ("Ben", [("bread", N), ("eggs", N)]), ("Cara", START + [("jam", H)])], f.y, 250, 40, offline=True,
                        holds_cards=[BASE + [("+ milk Ana#2", ANA)], BASE + [(DEL, BEN)], BASE + [("+ jam Cara#1", CARA)]]) + 14
    f.add(D.panel(40, f.y, 820, 70, RED, "#fdecea", sw=3))
    f.add(T("Ana says: add milk. Ben says: delete milk.", 450, f.y + 30, 22, RED, True, "middle"))
    f.add(T("The same item, two answers. Which one wins?", 450, f.y + 58, 22, RED, True, "middle"))
    f.y += 84
    band(f, [A2, B1, C1], "Three cards wait in three outboxes. Two of them are about milk.")
    o["05-the-clash-4-the-clash"] = f.svg()

    f = Frame("Cara's question: one milk row or two? Here the app uses the rule add wins", 5, cb)
    y = f.y + 4
    f.add(T("The signal comes back. Two milk cards reach Cara:", 24, y + 22, 22, INK, True))
    y += 40
    f.add(D.tchip(40, y, "+ milk Ana#2", ANA, "6:00")[0])
    f.add(D.icon("delete-card", 24, y + 48, 36)[0] + D.tchip(72, y + 50, DEL, BEN, "7:00")[0])
    f.y = y + 104
    f.y = D.decide(f, [("milk Ana#1", ANA, None, "removed", RED, "Ben's delete card names it. It becomes a grey row (a tombstone)."),
                       ("+ milk Ana#2", ANA, "6:00", "kept", GRN, "Ben's delete card does not name it. Ben never saw it.")])
    y = f.y + 4
    s, h = D.phone(40, y, "Cara", START + [("jam", N)], 250)
    f.add(s + D.tick(320, y + 92))
    f.add(D.lines("Cara's phone shows one milk row. Behind it is one add card: Ana#2.", 380, y + 40, 22, 480, GRN, True)[0])
    f.add(D.lines("Before the delete came, two add cards stood behind the one row: Ana#1 and Ana#2.", 380, y + 130, 21, 480, INK, True)[0])
    f.y = y + h + 14
    band(f, [A2, B1], "Two adds of the same thing are not a clash. Only an add and a delete clash.")
    o["05-the-clash-5-one-milk-or-two"] = f.svg()
    return o


# ---------------------------------------------------------------- 06 Each rule, walked through
OFF3 = [("Ana", START), ("Ben", [("bread", N), ("eggs", N)]), ("Cara", START + [("jam", H)])]
OFF3_HOLDS = [[("+ milk Ana#2", ANA)], [(DEL, BEN)], [("+ jam Cara#1", CARA)]]


def f_who(n, bid, t):
    f = Frame(t, n, [bid])
    f.y += D.phones_row(f, OFF3, f.y, 250, 40, offline=True, holds_cards=OFF3_HOLDS) + 10
    band(f, [A2, B1, C1], "Each phone holds one new card. Two of them are about milk.")
    return f.svg()


def f_travel(n, bid, t, cards=(A2, B1, C1), people=("Ana", "Ben", "Cara")):
    f = Frame(t, n, [bid])
    for who, c in zip(people, cards):
        f.add(D.icon(who.lower(), 30, f.y, 40)[0] + T(who + " sends", 80, f.y + 32, 22, D.PEOPLE[who], True))
        cs, _, ch = D.tchip_fit(215, f.y + 6, c[0], c[1], c[2], 20, 430)
        f.add(cs)
        my = f.y + 6 + ch / 2
        f.add(D.arrow(660, my, 708, my))
        for k, p in enumerate(("Ana", "Ben", "Cara")):
            f.add(f'<rect x="{722+k*44}" y="{my-25:.0f}" width="34" height="50" rx="7" fill="#fff" stroke="{D.PEOPLE[p]}" stroke-width="4"/>')
        f.y += max(64, ch + 18)
    f.add(T("to every phone", 783, f.y + 12, 20, GREY, True, "middle"))
    f.y += 26
    band(f, list(cards), "Each card carries its id and the time it was made.")
    return f.svg()


def f_end(n, bid, t, rows, kept, lost, msg, col, lost_label="Lost:", grey=None):
    f = Frame(t, n, [bid])
    f.y += D.phones_row(f, [("Ana", rows), ("Ben", rows), ("Cara", rows)], f.y, 250, 40) + 12
    if grey is None:
        kept_lost(f, kept, lost, lost_label)
    else:
        kept_lost(f, kept, [])
        if lost:
            kept_lost(f, [], lost, lost_label)
        x = 24
        gl = "Grey row:" if len(grey) == 1 else "Grey rows:"
        f.add(T(gl, x, f.y + 25, 22, GREY, True))
        x += D.tw(gl, 22) + 14
        for g in grey:
            s, w = D.chip(x, f.y, g, D.GREY_ROW)
            f.add(s)
            x += w + 10
        f.y += 48
        caption(f, "The delete card Ben#2 is not kept. Each phone applied it. It left the outboxes when every phone said got it.", INK, 20)
    caption(f, msg, col, 23)
    return f.svg()


END_KEEP = [("bread", N), ("eggs", N), ("jam", N), ("milk", N)]
END_GONE = [("bread", N), ("eggs", N), ("jam", N), ("milk", G)]


def p06():
    o = {"06-each-rule-0-title": D.title_card("Each rule, walked through", "The same clash, settled by each clash rule, step by step.",
                                             ["deltas--add-wins", "deltas--remove-wins", "deltas--last-writer-wins", "deltas--only-grows"])}
    for key, bid in (("add-wins", "deltas--add-wins"), ("remove-wins", "deltas--remove-wins"), ("last-writer-wins", "deltas--last-writer-wins")):
        o[f"06-each-rule-{key}-1-who-has-what"] = f_who(1, bid, "Offline, each phone has made one change: Ana added milk, Ben deleted milk, Cara added jam")
        o[f"06-each-rule-{key}-2-cards-travel"] = f_travel(2, bid, "The signal comes back. The three cards travel to every phone")

    f = Frame("Add wins: the delete card removes only the card it names, milk Ana#1", 3, ["deltas--add-wins"])
    f.add(D.icon("delete-card", 24, f.y, 40)[0] + T("The delete card names: milk Ana#1", 96, f.y + 30, 22, BEN, True))
    f.y += 56
    f.y = D.decide(f, [("milk Ana#1", ANA, None, "removed", RED, "Ben saw this card. His delete card names it, so it goes."),
                       ("+ milk Ana#2", ANA, "6:00", "kept", GRN, "Ben never saw this card. His delete card does not name it."), JAM])
    band(f, [("removed: milk Ana#1", RED), ("kept: + milk Ana#2", GRN), ("kept: + jam Cara#1", GRN)])
    o["06-each-rule-add-wins-3-each-phone-decides"] = f.svg()
    o["06-each-rule-add-wins-4-the-end"] = f_end(4, "deltas--add-wins", "Every phone shows bread, eggs, jam and milk. Nothing Ana added is lost",
                                                END_KEEP, ["+ eggs Ben#1", "+ milk Ana#2", "+ jam Cara#1"], ["milk Ana#1"], "Milk stays on every phone. Nothing Ana added is lost.", GRN,
                                                "Removed, as Ben asked:", grey=["milk Ana#1"])

    f = Frame("Remove wins: the delete also removes every milk add whose has-seen list does not include it", 3, ["deltas--remove-wins"])
    f.add(D.icon("delete-card", 24, f.y, 40)[0] + T("The delete card is Ben#2. Is it on each add's has-seen list?", 96, f.y + 30, 22, BEN, True))
    f.y += 56
    f.y = D.decide(f, [("milk Ana#1", ANA, None, "removed", RED, "Ben saw this card. His delete card names it, so it goes."),
                       ("+ milk Ana#2", ANA, "6:00", "removed", RED, "Its has-seen list stops at Ben#1. It does not include the delete, Ben#2. So it goes too.", "Ana#2, Ben#1"),
                       JAM + ("Ana#1, Ben#1, Cara#1",)], why_below=True)
    band(f, [("removed: milk Ana#1, + milk Ana#2", RED), ("kept: + jam Cara#1", GRN)],
         "If the add's has-seen list includes the delete, then the add stays. Else the delete wins. Page 13 shows an add that stays.")
    o["06-each-rule-remove-wins-3-each-phone-decides"] = f.svg()
    o["06-each-rule-remove-wins-4-the-end"] = f_end(4, "deltas--remove-wins", "Every phone shows bread, eggs and jam. Milk is gone, also Ana's new milk",
                                                   END_GONE, ["+ eggs Ben#1", "+ jam Cara#1"], ["milk Ana#1", "milk Ana#2"], "Milk is gone on every phone. Ana's new milk is lost.", RED,
                                                   "Removed:", grey=["milk Ana#1", "milk Ana#2"])

    f = Frame("Last writer wins: two cards touch milk. The later one, Ben's at 7:00, decides", 3, ["deltas--last-writer-wins"])
    s, h = D.timeline(24, f.y, f.w - 48, 5, 9, [("Ana", ANA, 6), ("Ben", BEN, 7), ("Cara", CARA, 8)])
    f.add(s)
    f.y += h + 10
    f.y = D.decide(f, [("+ milk Ana#2", ANA, "6:00", "loses", RED, "It touches milk at 6:00. That is before Ben's delete."),
                       (DEL, BEN, "7:00", "wins", GRN, "It touches milk at 7:00. That is later, so milk goes."),
                       ("+ jam Cara#1", CARA, "8:00", "kept", GRN, "Only this card touches jam. There is no clash.")], card_w=290, res_w=110)
    band(f, [("milk: 7:00 wins", BEN), ("jam: kept", CARA)], "The rule looks at the item, milk, and at the times. It does not look at the ids.")
    o["06-each-rule-last-writer-wins-3-each-phone-decides"] = f.svg()
    o["06-each-rule-last-writer-wins-4-the-end"] = f_end(4, "deltas--last-writer-wins", "Every phone shows bread, eggs and jam. Milk is gone: Ben's 7:00 delete was later",
                                                        END_GONE, ["+ eggs Ben#1", "+ jam Cara#1"], ["milk Ana#1", "milk Ana#2"], "Milk is gone: the later edit, Ben's at 7:00, decides.", RED,
                                                        "Removed:", grey=["milk, deleted at 7:00"])

    gb = ["deltas--only-grows"]
    f = Frame("Only grows: Ben's phone has no trash can. He can only add", 1, gb)
    y = f.y
    s, h = D.phone(40, y, "Ben", START, 250, offline=True)
    f.add(s + D.icon("trash", 340, y + 40, 70)[0] + D.cross(342, y + 56, RED, 1.6))
    f.add(D.lines("In this list nobody can delete. Ben bought the milk and wants it off the list, but there is no trash can to tap.", 450, y + 30, 22, 420, INK, True)[0])
    f.y = y + h + 12
    band(f, [A2, C1], "Only add cards exist. Ben sends nothing.")
    o["06-each-rule-only-grows-1-no-trash-can"] = f.svg()
    o["06-each-rule-only-grows-2-the-end"] = f_end(2, "deltas--only-grows", "The two add cards travel. Every phone shows bread, milk, eggs and jam",
                                                  [("bread", N), ("milk", N), ("eggs", N), ("jam", N)], ["milk", "jam"], [],
                                                  "Nothing is ever lost. But the list only gets longer.", GRN)
    return o


# ---------------------------------------------------------------- 07 Side by side
def two_cols(f, left, right, hl=None):
    """left/right: (title, colour, draw(f, x, y, w) -> height). Two columns of 420."""
    y = f.y
    hs = []
    for i, (t, col, dr) in enumerate((left, right)):
        x = 20 + i * 440
        f.add(f'<rect x="{x}" y="{y}" width="420" height="40" rx="10" fill="{col}"/>' + T(t, x + 210, y + 28, 22, "#fff", True, "middle"))
        hs.append(dr(f, x, y + 52, 420))
    f.y = y + 52 + max(hs) + 8


def col_rows(rows):
    """rows: (card, colour, time, result, result colour, why[, has seen]) inside one column: the card, then arrow, result and why."""
    def d(f, x, y, w):
        y0 = y
        for r in rows:
            t, col, time, res, rcol, why = r[:6]
            if len(r) > 6:
                cs, _, ch = D.seen_card(x + 6, y, t, r[6], col, time, 19)
            else:
                cs, _, ch = D.tchip_fit(x + 6, y, t, col, time, 19, w - 12)
            f.add(cs)
            y += ch + 8
            f.add(D.arrow(x + 14, y + 17, x + 44, y + 17, GREY, 3))
            rs, rw = D.chip(x + 52, y, res, rcol, 20)
            f.add(rs)
            tx, th = D.lines(why, x + 66 + rw, y - 2, 20, w - 72 - rw, INK, True, 25)
            f.add(tx)
            y += max(40, th + 8) + 12
        return y - y0
    return d


def col_phone(rows, note, ncol):
    def d(f, x, y, w):
        s, h = D.phone(x + 6, y, "Every", rows, 230, GREY, title="Every phone")
        f.add(s)
        tx, th = D.lines(note, x + 6, y + h + 2, 20, w - 12, ncol, True, 25)
        f.add(tx)
        return h + th + 8
    return d


def hl_row(f, x, y, i, w=230):
    yy = y + 50 + i * D.ROW_H - 4
    f.add(f'<rect x="{x}" y="{yy}" width="{w+12}" height="{D.ROW_H}" rx="10" fill="none" stroke="{AMB}" stroke-width="4"/>')
    f.add(T("differs", x + w + 20, yy + 28, 21, AMB_TXT, True))


def p07():
    o = {"07-side-by-side-0-title": D.title_card("Side by side", "Two pairs of rules that sound alike, on the same edits.",
                                                ["newest-whole-wins", "deltas--last-writer-wins", "deltas--remove-wins"])}
    pb = ["newest-whole-wins", "deltas--last-writer-wins"]
    f = Frame("The same edits for both rules: Ana adds milk at 6:00, Ben deletes it at 7:00, Cara adds jam at 8:00", 1, pb)
    caption(f, "Every phone at the start: bread, milk, eggs. Then, offline:", GREY, 22)
    s, h = D.timeline(24, f.y, f.w - 48, 5, 9, [("Ana", ANA, 6), ("Ben", BEN, 7), ("Cara", CARA, 8)])
    f.add(s)
    f.y += h + 10
    band(f, [("Ana: + milk", ANA, "6:00"), ("Ben: delete milk", BEN, "7:00"), ("Cara: + jam, saves her list", CARA, "8:00")])
    o["07-side-by-side-whole-vs-item-1-the-edits"] = f.svg()

    f = Frame("What travels: on the left, each whole list with one time; on the right, each change with its own time", 2, pb)
    two_cols(f, ("Newest whole list wins", D.CARA, col_rows([
        ("Ana: bread, milk, eggs", ANA, "6:00", "older", RED, "Older than Cara's list. It is thrown away."),
        ("Ben: bread, eggs", BEN, "7:00", "older", RED, "Older than Cara's. His delete is lost."),
        ("Cara: bread, milk, eggs, jam", CARA, None, "newest", GRN, "8:00 is the latest. Her whole list replaces all.")])),
        ("Last writer wins", D.CARA, col_rows([
            ("+ milk Ana#2", ANA, "6:00", "loses", RED, "Milk: 6:00 is before 7:00."),
            (DEL, BEN, "7:00", "wins", GRN, "Milk: 7:00 is later. Milk goes."),
            ("+ jam Cara#1", CARA, "8:00", "kept", GRN, "Jam: no clash.")])))
    band(f, [("one time per list", CARA), ("one time per item", CARA)])
    o["07-side-by-side-whole-vs-item-2-what-travels"] = f.svg()

    f = Frame("The endings differ in one row: milk stays on the left, milk is gone on the right", 3, pb)
    y = f.y
    two_cols(f, ("Newest whole list wins", D.CARA, col_phone([("bread", N), ("milk", N), ("eggs", N), ("jam", N)],
                                                             "Milk stays: it was on Cara's list. Ben's delete is lost.", AMB_TXT)),
             ("Last writer wins", D.CARA, col_phone([("bread", N), ("eggs", N), ("jam", N), ("milk", G)],
                                                    "Milk goes: Ben's delete is later. Jam stays.", AMB_TXT)))
    hl_row(f, 20, y + 52, 1, 236)
    hl_row(f, 460, y + 52, 3, 236)
    o["07-side-by-side-whole-vs-item-3-the-endings"] = f.svg()

    mb = ["merge-whole"]
    f = Frame("Way 1b on the same edits: the three whole lists travel, and each phone merges them", 1, mb)
    caption(f, "Each phone sends its whole list. Each phone keeps every item that is on any list.", GREY, 21)
    y = f.y
    for who, items in (("Ana", "bread, milk, eggs"), ("Ben", "bread, eggs"), ("Cara", "bread, milk, eggs, jam")):
        f.add(T(who + "'s list", 24, y + 25, 21, D.PEOPLE[who], True) + D.chip(170, y, items, D.PEOPLE[who])[0])
        if who == "Ben":
            f.add(T("milk deleted: not on his list", 420, y + 25, 20, BEN, True))
        y += 46
    f.add(T("=", 140, y + 26, 26, INK, True) + D.chip(170, y, "merged: bread, milk, eggs, jam", GRN)[0])
    f.y = y + 52
    caption(f, "Milk is on Ana's list and on Cara's list, so the merge keeps it. Ben's list only lacks milk. Nothing on it says that milk was deleted.", INK, 21)
    f.y += D.phones_row(f, [(p_, [("bread", N), ("milk", H if p_ == "Ben" else N), ("eggs", N), ("jam", N)]) for p_ in ("Ana", "Ben", "Cara")], f.y, 250, 40) + 12
    caption(f, "Milk is back on Ben's phone. The plain merge undid his delete.", RED, 23)
    o["07-side-by-side-merge-whole-1-merge"] = f.svg()

    f = Frame("What a merge needs to keep a delete: a grey row that the merge keeps too", 2, mb)
    cols = (("Plain merge", GREY, [("bread", N), ("milk", H), ("eggs", N), ("jam", N)], "Milk is back. Ben's delete is undone.", RED),
            ("2P-Set", BEN, [("bread", N), ("eggs", N), ("jam", N), ("milk", HIDR)], "A grey row per item. Milk stays gone, and can never be added again.", AMB_TXT),
            ("OR-Set", GRN, [("bread", N), ("milk Ana#2", N), ("eggs", N), ("jam", N), ("milk Ana#1", HIDR)],
             "A grey row per card id. Ana#1 stays gone. Ana#2 stays: the ending of add wins.", GRN))
    y, hmax = f.y, 0
    for i, (name, col, rows, note, ncol) in enumerate(cols):
        x = 30 + i * 290
        s_, h_ = D.phone(x, y, "", rows, 250, col, title=name)
        tx, th = D.lines(note, x, y + h_ + 2, 20, 250, ncol, True, 25)
        f.add(s_ + tx)
        hmax = max(hmax, h_ + th + 8)
    f.y = y + hmax + 8
    band(f, [("the grey rows travel with the list", D.GREY_ROW)], "If each list also keeps a grey row for each delete, and the merge keeps every grey row, then a delete stays a delete.")
    o["07-side-by-side-merge-whole-2-what-it-needs"] = f.svg()

    rb = ["deltas--remove-wins", "deltas--last-writer-wins"]
    f = Frame("The same three cards, one new time: Ana makes her card Ana#2 later, at 9:00", 1, rb)
    caption(f, "Every phone at the start: bread, milk, eggs. Then, offline, Ben deletes milk at 7:00, Cara adds jam at 8:00, Ana adds milk at 9:00:", GREY, 22)
    s, h = D.timeline(24, f.y, f.w - 48, 6, 10, [("Ben", BEN, 7), ("Cara", CARA, 8), ("Ana", ANA, 9)])
    f.add(s)
    f.y += h + 10
    band(f, [(DEL, BEN, "7:00"), ("+ jam Cara#1", CARA, "8:00"), ("+ milk Ana#2", ANA, "9:00")],
         "The same three cards travel for both rules. Now Ana's add is the latest.")
    o["07-side-by-side-remove-vs-last-1-the-edits"] = f.svg()

    f = Frame("Each rule decides about milk: remove wins ignores the time, last writer wins follows it", 2, rb)
    y = f.y
    two_cols(f, ("Remove wins", RED, col_rows([
        (DEL, BEN, "7:00", "wins", GRN, "It removes every milk add whose has-seen list does not include it."),
        ("+ milk Ana#2", ANA, "9:00", "removed", RED, "Removed, though it is later. Its has-seen list does not include Ben#2.", "Ana#2, Ben#1")])),
        ("Last writer wins", D.CARA, col_rows([
            (DEL, BEN, "7:00", "loses", RED, "7:00 is before 9:00."),
            ("+ milk Ana#2", ANA, "9:00", "wins", GRN, "9:00 is later. Milk stays. This rule does not read the has-seen list.", "Ana#2, Ben#1")])))
    f.add(T("Jam is kept by both rules: nobody deleted it.", 24, f.y + 20, 21, GREY, True))
    f.y += 34
    yy = f.y
    two_cols(f, ("Every phone ends with", RED, col_phone(END_GONE, "Milk is gone, though Ana added it last.", AMB_TXT)),
             ("Every phone ends with", D.CARA, col_phone(END_KEEP, "Milk stays: Ana's add at 9:00 is the later edit.", AMB_TXT)))
    hl_row(f, 20, yy + 52, 3, 236)
    hl_row(f, 460, yy + 52, 3, 236)
    o["07-side-by-side-remove-vs-last-2-decide-and-end"] = f.svg()

    f = Frame("Recap: every option and its ending on the same edits", None, ["all-the-options"])
    caption(f, "The edits: Ana adds milk at 6:00. Ben deletes milk at 7:00. Cara adds jam at 8:00.", GREY, 21)
    for iid, name, end, col in (("newest-whole-wins", "Newest whole list wins", "Cara's whole list wins. Milk stays, Ben's delete is lost.", AMB_TXT),
                                ("merge-whole", "Merge the whole lists", "A plain merge keeps milk. Ben's delete is undone.", AMB_TXT),
                                ("lock", "A lock", "Nobody can edit while offline. There is no clash.", RED),
                                ("server", "A server sets the order", "Edits wait for a signal. Milk follows the server's order.", GREY),
                                ("add-wins", "Add wins", "Milk stays: Ana's new milk. Jam stays.", GRN),
                                ("remove-wins", "Remove wins", "Milk is gone, also Ana's new milk. Jam stays.", RED),
                                ("last-writer-wins", "Last writer wins", "Milk is gone: 7:00 is later than 6:00. Jam stays.", RED),
                                ("only-grows", "Only grows", "Ben cannot delete. Milk and jam stay.", GRN)):
        f.add(D.panel(20, f.y, f.w - 40, 66, D.LIGHT, "#fff", sw=2, rx=10))
        f.add(D.icon(iid, 32, f.y + 9, 36)[0] + T(name, 120, f.y + 28, 21, INK, True) + T(end, 120, f.y + 55, 20, col, True))
        f.y += 74
    o["07-side-by-side-recap"] = f.svg()
    return o


# ---------------------------------------------------------------- 08 When to use each
def p08():
    o = {"08-when-to-use-each-0-title": D.title_card("When to use each", "One small scene per rule: where it fits, and what goes wrong with the others.",
                                                    ["deltas--add-wins", "deltas--remove-wins", "deltas--last-writer-wins"])}
    ab = ["deltas--add-wins"]
    f = Frame("Two wishes about milk: Ana needs more milk for a cake, Ben bought the milk he saw", 1, ab)
    for i, (who, wish, card) in enumerate((("Ana", "Ana plans a cake. She needs more milk, so she adds milk again.", A2),
                                           ("Ben", "Ben buys the milk he saw, Ana#1. He deletes milk.", B1))):
        y = f.y + i * 100
        f.add(D.panel(20, y, f.w - 40, 88, D.PEOPLE[who], "#fff", sw=3))
        f.add(D.icon(who.lower(), 34, y + 16, 50)[0] + T(wish, 100, y + 32, 20, D.PEOPLE[who], True))
        f.add(D.tchip(100, y + 44, card[0], card[1], card[2])[0])
    f.y += 210
    band(f, [A2, B1])
    o["08-when-to-use-each-add-wins-1-two-wishes"] = f.svg()

    f = Frame("With add wins, Ana's new milk stays and she buys it. If the delete wiped it, nobody would buy milk for the cake", 2, ab)
    two_cols(f, ("Add wins", GRN, col_phone([("bread", N), ("eggs", N), ("milk", N)],
                                            "Milk stays: Ana#2, for the cake. Ana#1, the milk Ben bought, is gone.", GRN)),
             ("If remove won", RED, col_phone([("bread", N), ("eggs", N), ("milk", G)], "Milk is gone. Nobody buys milk for the cake.", RED)))
    caption(f, "Nobody's item should vanish by accident.", GRN, 24, anchor="middle")
    o["08-when-to-use-each-add-wins-2-the-endings"] = f.svg()

    rb = ["deltas--remove-wins"]
    mem = [("Ana (owner)", N), ("Ben", N), ("Cara", N), ("Dan", N)]
    f = Frame("The list also has a members list: who may see the list. Ana, Ben, Cara and Dan are members", 1, rb)
    f.y += D.phones_row(f, [("Ana", mem), ("Ben", mem)], f.y, 260, 160, holds_cards=[[("+ Dan Ana#3", ANA)]] * 2) + 10
    band(f, [("+ Dan Ana#3", ANA)], "The members list is a set too: each person is in it or not.")
    o["08-when-to-use-each-remove-wins-1-members"] = f.svg()

    f = Frame("Ana, the owner, deletes Dan at 9:00. Dan may no longer see the list", 2, rb)
    y = f.y
    s, h = D.phone(40, y, "Ana", [("Ana (owner)", N), ("Ben", N), ("Cara", N), ("Dan", X)], 260)
    f.add(s + D.chip(318, y + 72, "Dan", GREY)[0] + D.arrow(358, y + 110, 398, y + 142, RED, 4) + D.icon("trash", 388, y + 138, 70)[0])
    f.add(D.icon("delete-card", 480, y + 30, 44)[0] + T("Ana's delete card", 550, y + 60, 21, ANA, True))
    f.add(D.tchip_fit(480, y + 96, "delete Dan Ana#4 (names Ana#3)", ANA, "9:00", 19, f.w - 500)[0])
    f.y = y + h + 12
    band(f, [("delete Dan Ana#4 (names Ana#3)", ANA, "9:00")])
    o["08-when-to-use-each-remove-wins-2-owner-removes"] = f.svg()

    f = Frame("Ben is offline. He still sees Dan. At 9:30 he gives Dan a task, and that adds Dan again", 3, rb)
    y = f.y
    s, h = D.phone(40, y, "Ben", mem + [("task: eggs, for Dan", H)], 300, offline=True)
    f.add(s)
    f.add(D.lines("In this app, giving Dan a task also sends a card: + Dan. It makes sure Dan is a member.", 380, y + 10, 22, 480, INK, True)[0])
    f.add(D.tchip(380, y + 150, "+ Dan Ben#3", BEN, "9:30")[0])
    f.y = y + h + 12
    band(f, [("+ Dan Ben#3", BEN, "9:30")], "Ben never saw the delete. Ana's delete card does not name Ben#3.")
    o["08-when-to-use-each-remove-wins-3-ben-adds-dan"] = f.svg()

    mem_out = [("Ana (owner)", N), ("Ben", N), ("Cara", N), ("Dan", G)]
    mem_in = [("Ana (owner)", N), ("Ben", N), ("Cara", N), ("Dan", N)]
    f = Frame("The cards meet. Remove wins keeps Dan out. Add wins would let Dan back in: a leak", 4, rb)
    band(f, [("delete Dan Ana#4 (names Ana#3)", ANA, "9:00"), ("+ Dan Ben#3", BEN, "9:30")], "Same person, two answers. Is Dan in or out?")
    two_cols(f, ("Remove wins", RED, col_phone(mem_out, "Dan stays out. Safe: the owner's delete holds.", GRN)),
             ("If add won", GRN, col_phone(mem_in, "Dan is back in. He can see the list again. A leak.", RED)))
    caption(f, "A delete must not be undone by someone who did not know about it.", RED, 22, anchor="middle")
    o["08-when-to-use-each-remove-wins-4-cards-meet"] = f.svg()

    lb = ["deltas--last-writer-wins"]
    f = Frame("Butter is on the list. At 6:00 Ben, offline, adds butter again. At 7:00 Ana buys butter and deletes it", 1, lb)
    s, h = D.timeline(24, f.y, f.w - 48, 5, 9, [("Ben", BEN, 6), ("Ana", ANA, 7)])
    f.add(s)
    f.y += h + 10
    f.y = D.decide(f, [("+ butter Ben#4", BEN, "6:00", "older", RED, "Ben thought: we need butter."),
                       ("delete butter Ana#5 (names Cara#2)", ANA, "7:00", "later", GRN, "Ana stands in the shop with the butter in her bag.")], card_w=280, res_w=110, why_below=True)
    band(f, [("+ butter Ben#4", BEN, "6:00"), ("delete butter Ana#5 (names Cara#2)", ANA, "7:00")],
         "Ana saw only the old card, Cara#2. Her delete card does not name Ben#4.")
    o["08-when-to-use-each-last-writer-wins-1-butter"] = f.svg()

    f = Frame("The latest decision counts: with last writer wins butter goes. Add wins keeps it, and they buy it twice", 2, lb)
    two_cols(f, ("Last writer wins", D.CARA, col_phone([("bread", N), ("eggs", N), ("butter", G)], "Butter goes: Ana's 7:00 delete is later. She bought it.", GRN)),
             ("If add won", GRN, col_phone([("bread", N), ("eggs", N), ("butter", N)], "Butter stays. Someone buys it a second time.", RED)))
    caption(f, "This works only if the phone clocks are right.", AMB_TXT, 22, anchor="middle")
    o["08-when-to-use-each-last-writer-wins-2-the-endings"] = f.svg()
    return o


def scenes():
    out = {}
    for fn in (p01, p02, p03, p04, p05, p06, p07, p08):
        for k, v in fn().items():
            out[f"{FOLDER}/pictures/src/{k}.svg"] = v
    return out
