"""Scenes of chapter 10 (Set), pages 09 to 13: one picture per frame.

Same story and ids as tools/scenes/set10.py (pages 01 to 08). New cards here go on counting:
Cara#2 is butter (page 08). Ana#6 is tea on the plane (page 09, days after page 08), Ana#7 is tea after the cleanup (page 13), Ben#5 and Cara#3 are rice, Ben#6 deletes rice, Ben#7 is Ben's rice again, Ben#8 deletes tea (page 13).
A hidden row is a phone row of style "t": grey, dashed, with the tombstone icon.
The app scenes of page 11 are sketches of app screens: no logos.
scenes() returns {name: svg text}; tools/make_scenes.py writes them to 3-the-structures/10-set/pictures/src/.
"""
from components import draw as D
from components.draw import ANA, BEN, CARA, GRN, RED, GREY, INK, AMB, AMB_TXT, T, Frame
from scenes.set10 import (FOLDER, N, H, G, X, Dd, START, DEL, A2, B1, C1, OFF3, OFF3_HOLDS, END_KEEP,
                          caption, band, kept_lost, two_cols, col_rows, col_phone, hl_row)

HID = "t"
GREY_ROW = D.GREY_ROW


def person(f, who, x, y, h=40):
    f.add(D.icon(who.lower(), x, y, h)[0])


def app(x, y, who, rows, w=260, name="Shopping list", offline=False, title=None):
    """A sketch of an app screen: a window bar with the person's name, the app's name, one row per item. Returns (svg, height)."""
    col = D.PEOPLE.get(who, GREY)
    h = 44 + 34 + len(rows) * D.ROW_H + 8 + (44 if offline else 0)
    s = D.panel(x, y, w, h, col, "#fff", sw=4, rx=14)
    s += f'<path d="M{x} {y+14} a14 14 0 0 1 14 -14 h{w-28} a14 14 0 0 1 14 14 v30 h-{w} z" fill="{D.ROW_FILL}"/>'
    for k in range(3):
        s += f'<circle cx="{x+18+k*16}" cy="{y+22}" r="5" fill="{D.LIGHT}"/>'
    s += T(title or (who + "'s app"), x + w - 14, y + 29, 20, col, True, "end")
    s += T(name, x + 16, y + 68, 19, GREY, True)
    for i, (t, st) in enumerate(rows):
        yy = y + 80 + i * D.ROW_H
        fill = {"h": D.AMB_FILL, "g": "#fff", "t": "#f1f2f4"}.get(st, D.ROW_FILL)
        stroke = {"h": AMB, "g": RED, "t": "#a9aeb6"}.get(st, D.LIGHT)
        dash = {"g": ' stroke-dasharray="6 4"', "t": ' stroke-dasharray="5 4"'}.get(st, "")
        s += f'<rect x="{x+10}" y="{yy}" width="{w-20}" height="{D.ROW_H-8}" rx="8" fill="{fill}" stroke="{stroke}" stroke-width="2.5"{dash}/>'
        s += f'<circle cx="{x+30}" cy="{yy+17}" r="8" fill="#fff" stroke="{GREY}" stroke-width="2.5"/>'
        tc = RED if st == "g" else (GREY_ROW if st == "t" else INK)
        s += T(t, x + 48, yy + 25, 21, tc, st == "h")
    if offline:
        s += D.use("offline", x + w - 62, y + h - 50, 50, 42) + T("offline", x + 16, y + h - 18, 20, GREY, True)
    return s, h


def apps_row(f, people, y, w=260, gap=120, notes=None, **kw):
    x0 = (f.w - (len(people) * w + (len(people) - 1) * gap)) / 2
    hm = 0
    for i, (who, rows) in enumerate(people):
        x = x0 + i * (w + gap)
        s, h = app(x, y, who, rows, w, **kw)
        f.add(s)
        if notes and notes[i]:
            tx, th = D.lines(notes[i], x + w / 2, y + h + 4, 20, w + gap - 20, D.PEOPLE.get(who, GREY), True, 25, "middle")
            f.add(tx)
            h += th + 10
        hm = max(hm, h)
    return hm


def mapping(f, iid, text):
    """The told mapping line at the top of an app scene: the structure icon and one plain line."""
    s, iw = D.icon(iid, 24, f.y, 40 if iid == "set" else 34)
    f.add(s)
    tx, th = D.lines(text, 24 + iw + 14, f.y - 2, 21, f.w - iw - 70, INK, True, 27)
    f.add(tx)
    f.y += max(th, 46) + 12


def question(f, text):
    f.add(D.panel(120, f.y, 660, 60, AMB, "#fff6e0", dash=True))
    f.add(T(text, 450, f.y + 40, 24, AMB_TXT, True, "middle"))
    f.y += 76


# ---------------------------------------------------------------- 09 A server sets the order
def p09():
    o = {"09-a-server-sets-the-order-0-title": D.title_card("A server sets the order", "One computer in the middle numbers every change. Every phone follows the numbers.", ["server-order"])}
    sb = ["server-order"]
    f = Frame("Offline, each phone has made one change. With a server, the cards wait for the signal", 1, sb)
    f.y += D.phones_row(f, OFF3, f.y, 250, 40, offline=True, holds_cards=OFF3_HOLDS) + 10
    band(f, [A2, B1, C1], "The same three cards as on page 05. This time they go to the server, not to the other phones.")
    o["09-a-server-sets-the-order-1-who-has-what"] = f.svg()

    f = Frame("The signal comes back. Every card goes to the server. Ben's card gets there first", 2, sb)
    y0 = f.y
    for who, c, arr in (("Ben", B1, "arrives 1st"), ("Ana", A2, "arrives 2nd"), ("Cara", C1, "arrives 3rd")):
        person(f, who, 24, f.y)
        f.add(T(who, 74, f.y + 30, 22, D.PEOPLE[who], True))
        f.add(D.tchip_fit(140, f.y + (0 if " (" in c[0] else 6), c[0], c[1], c[2], 19, 410)[0])
        f.add(T(arr, 566, f.y + 30, 21, INK, True))
        f.add(D.arrow(712, f.y + 23, 756, y0 + 80 + (f.y - y0) * 0.17, GREY, 3))
        f.y += 72
    f.add(D.icon("server", 768, y0 + 54, 64)[0] + T("the server", 822, y0 + 170, 21, GREY, True, "middle"))
    f.y += 8
    band(f, [("1st Ben, 2nd Ana, 3rd Cara", GREY)], "The server counts the cards in the order they reach it. The times on the cards do not decide.")
    o["09-a-server-sets-the-order-2-to-the-server"] = f.svg()

    f = Frame("The server numbers the cards in the order they came, and runs them on its one list", 3, sb)
    f.y = D.decide(f, [("#1 delete milk Ben#2", BEN, None, "milk goes", RED, "Card 1: milk is on the list, so it goes."),
                       ("#2 + milk Ana#2", ANA, None, "milk is back", GRN, "Card 2: milk is not on the list now, so it is added again."),
                       ("#3 + jam Cara#1", CARA, None, "jam added", GRN, "Card 3: nobody else touched jam.")], card_w=230, res_w=150)
    caption(f, "The server does not read the ids. It runs each card on its one list, as the list is at that moment.", INK, 21)
    f.add(f'<line x1="24" y1="{f.y}" x2="{f.w-24}" y2="{f.y}" stroke="{D.LIGHT}" stroke-width="3" stroke-dasharray="8 6"/>')
    f.y += 14
    caption(f, "What if Ana's card had come first?", AMB_TXT, 22)
    f.y = D.decide(f, [("#1 + milk Ana#2", ANA, None, "milk stays", GREY, "Milk is on the list already."),
                       ("#2 delete milk Ben#2", BEN, None, "milk goes", RED, "Then the delete runs last. Milk would end gone.")], card_w=230, res_w=150)
    o["09-a-server-sets-the-order-3-numbers"] = f.svg()

    f = Frame("Every phone gets the numbered cards and runs them in the same order. All show the same list", 4, sb)
    f.y += D.phones_row(f, [("Ana", END_KEEP), ("Ben", END_KEEP), ("Cara", END_KEEP)], f.y, 250, 40) + 12
    caption(f, "Milk stays: Ana's card came after Ben's. Jam stays.", GRN, 23)
    band(f, [("#1 delete milk Ben#2", BEN), ("#2 + milk Ana#2", ANA), ("#3 + jam Cara#1", CARA)], "Every phone runs card 1, then card 2, then card 3. Same order, same list.")
    o["09-a-server-sets-the-order-4-every-phone-follows"] = f.svg()

    f = Frame("The cost: days later, Ana is on a plane. Her new card has no number yet, so it does not count", 5, sb)
    f.add(D.use("plane", 40, f.y, 90, 46) + T("on a plane", 140, f.y + 32, 22, GREY, True))
    f.y += 60
    y = f.y
    s, h = D.phone(40, y, "Ana", [("bread", N), ("eggs", N), ("jam", N), ("milk", N), ("tea: waiting", Dd)], 250, offline=True)
    f.add(s)
    s2, h2 = D.phone(610, y, "Ben", [("bread", N), ("eggs", N), ("jam", N), ("milk", N)], 250)
    f.add(s2)
    f.add(D.lines("Days later, Ana adds tea at 10:00. Her card waits in her outbox, with no number.", 310, y + 10, 21, 280, ANA, True, 26)[0])
    f.add(D.lines("Ben does not see tea yet.", 310, y + 150, 21, 280, BEN, True, 26)[0])
    f.y = y + max(h, h2) + 12
    band(f, [("+ tea Ana#6", ANA, "10:00"), ("number: none yet", GREY)], "With a server, an edit counts only when it has its number. That needs a signal.")
    o["09-a-server-sets-the-order-5-the-cost"] = f.svg()
    return o


# ---------------------------------------------------------------- 10 Deletes and hidden rows
HB = ["hidden-row"]


def p10():
    o = {"10-deletes-0-title": D.title_card("Deletes and hidden rows", "A delete leaves a hidden mark in every phone. Why it is there, and when it can go.", HB)}
    f = Frame("A delete card and a hidden row are two different things", 1, HB)

    def card_col(f, x, y, w):
        f.add(D.icon("delete-card", x + 20, y + 4, 70)[0])
        f.add(D.chip(x + 20, y + 100, DEL, BEN, 20)[0])
        f.add(D.arrow(x + 30, y + 160, x + 360, y + 160, BEN, 4))
        tx, th = D.lines("A message: one card. The outbox sends it until every phone says got it. Then it is gone.", x + 20, y + 176, 21, w - 40, BEN, True, 27)
        f.add(tx)
        return 176 + th + 10

    def row_col(f, x, y, w):
        s, h = D.phone(x + 20, y, "Ben", [("bread", N), ("eggs", N), ("milk Ana#1", HID)], 260)
        f.add(s)
        tx, th = D.lines("A memory. It stays in each phone, out of sight: milk Ana#1 was deleted.", x + 20, y + h + 6, 21, w - 40, GREY, True, 27)
        f.add(tx)
        return h + th + 16
    two_cols(f, ("The delete card (an envelope)", BEN, card_col), ("The hidden row (a grey row)", GREY_ROW, row_col))
    band(f, [("delete card: travels", BEN), ("hidden row: stays", GREY_ROW)])
    o["10-deletes-1-two-things"] = f.svg()

    f = Frame("Ben deletes milk. Milk leaves his screen. A grey row stays in his phone, hidden", 2, HB)
    y = f.y
    for x, t in ((20, "before"), (330, "Ben sees after"), (640, "his phone keeps")):
        f.add(T(t, x + 120, y + 20, 21, GREY, True, "middle"))
    y += 32
    f.add(D.phone(20, y, "Ben", [("bread", N), ("milk", X), ("eggs", N)], 240)[0])
    f.add(D.phone(330, y, "Ben", [("bread", N), ("eggs", N)], 240)[0])
    f.add(D.phone(640, y, "Ben", [("bread", N), ("eggs", N), ("milk Ana#1", HID)], 240)[0])
    f.add(D.icon("trash", 274, y + 56, 40)[0] + D.arrow(266, y + 130, 324, y + 130, RED, 4))
    f.add(D.lines("You do not see the grey row. The phone uses it.", 640, y + D.phone_h(3) + 4, 20, 240, GREY, True, 25)[0])
    f.y = y + D.phone_h(3) + 92
    band(f, [(DEL, BEN)], "The delete card reaches Cara. Ana has no signal, so it waits in Ben's outbox. Each phone that gets it keeps the same grey row.")
    o["10-deletes-2-ben-deletes-milk"] = f.svg()

    f = Frame("Ana's signal comes back. Her outbox sends + milk Ana#1 to Ben again, late", 3, HB)
    y = f.y + 10
    person(f, "Ana", 70, y + 40, 50)
    f.add(T("Ana's outbox", 96, y + 120, 21, ANA, True, "middle"))
    f.add(D.chip(170, y + 50, "+ milk Ana#1", ANA)[0])
    f.add(D.arrow(350, y + 67, 470, y + 67, ANA, 4))
    f.add(T("late", 410, y + 100, 21, GREY, True, "middle"))
    s, h = D.phone(490, y, "Ben", [("bread", N), ("eggs", N), ("milk Ana#1", HID)], 260)
    f.add(s)
    f.y = y + h + 16
    lab = "And Ben's outbox sends to Ana:"
    f.add(T(lab, 24, f.y + 24, 20, BEN, True))
    f.add(D.chip(40 + D.tw(lab, 20), f.y, DEL, BEN, 19)[0])
    f.y += 52
    question(f, "What does Ben's phone do with it?")
    band(f, [("+ milk Ana#1, again", ANA)], "On page 04, test 2, Ben's got it never reached Ana: she had no signal. So the card is still in her outbox. Same card, same id.")
    o["10-deletes-3-a-late-card"] = f.svg()

    f = Frame("The same late card on two phones: with the grey row, and without it", 4, HB)
    y = f.y

    def late(withrow):
        def d(f, x, y, w):
            rows = [("bread", N), ("eggs", N)] + ([("milk Ana#1", HID)] if withrow else [("no grey row", "q")])
            s, h = D.phone(x + 6, y, "Ben", rows, 230)
            f.add(s)
            yy = y + h + 8
            f.add(T("late card:", x + 6, yy + 24, 20, GREY, True) + D.chip(x + 122, yy, "+ milk Ana#1", ANA, 19)[0])
            f.add(D.arrow(x + 120, yy + 44, x + 120, yy + 76, GREY, 4))
            yy += 84
            end = [("bread", N), ("eggs", N)] + ([("milk Ana#1", HID)] if withrow else [("milk", H)])
            s2, h2 = D.phone(x + 6, yy, "Ben", end, 230)
            f.add(s2)
            msg = ("The grey row says Ana#1 was deleted. The card is ignored. Milk stays gone." if withrow
                   else "Nothing says Ana#1 was deleted. The card is applied. Milk comes back.")
            tx, th = D.lines(msg, x + 6, yy + h2 + 4, 20, w - 12, GRN if withrow else RED, True, 25)
            f.add(tx)
            return yy - y + h2 + th + 10
        return d
    two_cols(f, ("With the grey row", GRN, late(True)), ("Without it", RED, late(False)))
    hl_row(f, 20, y + 52 + D.phone_h(3) + 8 + 84, 2, 220)
    hl_row(f, 460, y + 52 + D.phone_h(3) + 8 + 84, 2, 220)
    caption(f, "Without the grey row, a deleted item comes back.", RED, 22, anchor="middle")
    o["10-deletes-4-with-and-without"] = f.svg()

    f = Frame("Grey rows pile up: every delete leaves one, in every phone", 5, HB)
    y = f.y
    s, h = D.phone(24, y, "Ben", [("bread", N), ("milk Ana#1", HID), ("eggs Ben#1", HID), ("jam Cara#1", HID), ("butter Cara#2", HID)], 280)
    f.add(s)
    f.add(D.lines("The screen shows one item. The phone keeps four grey rows.", 24, y + h + 4, 20, 300, GREY, True, 25)[0])
    bx, by = 380, y + 20
    f.add(T("Grey rows in each phone", bx, by + 4, 21, INK, True))
    for i, (day, n) in enumerate((("Mon", 1), ("Tue", 2), ("Wed", 3), ("Thu", 4))):
        yy = by + 24 + i * 50
        f.add(T(day, bx, yy + 26, 20, GREY, True))
        for k in range(n):
            f.add(f'<rect x="{bx+60+k*100}" y="{yy}" width="92" height="36" rx="8" fill="#f1f2f4" stroke="#a9aeb6" stroke-width="2.5" stroke-dasharray="5 4"/>')
            f.add(D.use("tombstone", bx + 92 + k * 100, yy + 6, 24, 24))
    f.add(T("Each delete adds a row. The list gets", bx, by + 250, 20, RED, True) + T("shorter, but the phone's data grows.", bx, by + 276, 20, RED, True))
    f.y = y + max(h + 90, 310)
    band(f, [("4 deletes = 4 grey rows", GREY_ROW)], "The grey rows cost memory on every phone, and time to send.")
    o["10-deletes-5-pile-up"] = f.svg()

    f = Frame("Cleanup: every phone confirms it saw the four deletes. Then the four grey rows can go", 6, HB)
    y = f.y + 6
    for i, who in enumerate(("Ana", "Ben", "Cara")):
        x = 40 + i * 110
        person(f, who, x, y, 44)
        f.add(D.tick(x + 6, y + 70) + T("saw it", x + 22, y + 120, 20, GRN, True, "middle"))
    f.add(D.arrow(360, y + 50, 410, y + 50, GRN, 4))
    f.add(D.icon("trash", 440, y - 4, 60)[0])
    for k, g in enumerate(("milk Ana#1", "eggs Ben#1", "jam Cara#1", "butter Cara#2")):
        f.add(D.chip(392, y + 66 + k * 40, g, GREY_ROW, 18, 164)[0])
    f.add(D.arrow(560, y + 50, 610, y + 50, GRN, 4))
    s, h = D.phone(630, y - 10, "Ben", [("bread", N)], 240)
    f.add(s + T("0 grey rows", 750, y - 10 + h + 26, 21, GRN, True, "middle"))
    f.y = y + max(h + 30, 66 + 4 * 40 + 10)
    caption(f, "Every phone has seen all four deletes, and has no older card left to send. So no late copy can still come. This cleanup is garbage collection.", INK, 21)
    band(f, [("saw it: Ana, Ben, Cara", GRN), ("grey rows: all four removed", GREY_ROW)], "Each phone tells the others two things: the cards it has seen, and that its outbox holds no older card.")
    o["10-deletes-6-cleanup"] = f.svg()
    return o


# ---------------------------------------------------------------- 11 In real apps
def p11():
    o = {"11-in-real-apps-0-title": D.title_card("In real apps", "The same problem in apps you know. Each app picked one way from the tree.",
                                                ["deltas--add-wins", "newest-whole-wins", "deltas--last-writer-wins"])}
    ab = ["deltas--add-wins"]
    f = Frame("A shared shopping-list app, offline: Ana adds milk again, Ben deletes the milk he bought", 1, ab)
    mapping(f, "set-list", "A made-up app. Each line is one item of our list. It sends operations and uses add wins.")
    f.y += apps_row(f, [("Ana", [("bread", N), ("milk", H), ("eggs", N)]), ("Ben", [("bread", N), ("eggs", N), ("milk", G)])], f.y,
                    offline=True, notes=["Ana taps + milk at 6:00, for a cake.", "Ben taps the trash can on milk at 7:00."]) + 6
    band(f, [A2, B1])
    o["11-in-real-apps-list-1-two-moves"] = f.svg()

    f = Frame("Back online. The cards cross, and each app reads the delete card word for word", 2, ab)
    f.add(D.icon("delete-card", 24, f.y, 40)[0] + T("The delete card names: milk Ana#1", 96, f.y + 30, 22, BEN, True))
    f.y += 56
    f.y = D.decide(f, [("milk Ana#1", ANA, None, "removed", RED, "Ben saw this card and bought this milk. It goes."),
                       ("+ milk Ana#2", ANA, "6:00", "kept", GRN, "Ben never saw this card. His delete card does not name it.")])
    band(f, [("removed: milk Ana#1", RED), ("kept: + milk Ana#2", GRN)])
    o["11-in-real-apps-list-2-each-app-decides"] = f.svg()

    f = Frame("What both see: milk stays. It is Ana's new milk, for the cake", 3, ab)
    end = [("bread", N), ("eggs", N), ("milk", H)]
    f.y += apps_row(f, [("Ana", end), ("Ben", end)], f.y) + 12
    kept_lost(f, ["milk Ana#2"], ["milk Ana#1"], "Removed, as Ben asked:")
    o["11-in-real-apps-list-3-what-both-see"] = f.svg()

    nb = ["newest-whole-wins"]
    f = Frame("An app built on Ditto keeps the list as one value. Offline, Ana adds milk and Ben adds eggs", 1, nb)
    mapping(f, "set-list", "In this app, the whole list is one value (an array). Ana and Ben are two people using it offline.")
    f.y += apps_row(f, [("Ana", [("bread", N), ("milk", H)]), ("Ben", [("bread", N), ("eggs", H)])], f.y, name="List app on Ditto",
                    offline=True, notes=["Ana adds milk at 6:00.", "Ben adds eggs at 7:00."]) + 6
    band(f, [("whole list: bread, milk", ANA, "6:00"), ("whole list: bread, eggs", BEN, "7:00")], "Each app saves its whole list, with the time.")
    o["11-in-real-apps-ditto-1-two-moves"] = f.svg()

    f = Frame("Back online. Each app sends its whole list. The later one, Ben's at 7:00, replaces the other", 2, nb)
    s, h = D.timeline(24, f.y, f.w - 48, 5, 8, [("Ana", ANA, 6), ("Ben", BEN, 7)])
    f.add(s)
    f.y += h + 10
    f.y = D.decide(f, [("Ana's whole list", ANA, "6:00", "replaced", RED, "6:00 is earlier. Her whole list goes, milk too."),
                       ("Ben's whole list", BEN, "7:00", "kept", GRN, "7:00 is later. This list replaces the other one.")], card_w=270, res_w=150)
    o["11-in-real-apps-ditto-2-the-later-list-wins"] = f.svg()

    f = Frame("What both see: bread and eggs. Ana's milk is lost, and nobody is told", 3, nb)
    end = [("bread", N), ("eggs", N), ("milk", G)]
    f.y += apps_row(f, [("Ana", end), ("Ben", end)], f.y, name="List app on Ditto") + 12
    caption(f, "Milk is lost. No error, no warning.", RED, 24, anchor="middle")
    o["11-in-real-apps-ditto-3-what-both-see"] = f.svg()

    lb = ["deltas--last-writer-wins"]
    feed = "Band page feed"
    f = Frame("A music feed, kept in several copies. Ana posts a track at 6:00. Ben deletes it at 7:00", 1, lb)
    mapping(f, "set", "In this app, a feed is a list of posts. Each post is one item of our list. Ana and Ben run one band page.")
    f.y += apps_row(f, [("Ana", [("Sun", N), ("Rain", H)]), ("Ben", [("Sun", N), ("Rain", G)])], f.y, name=feed,
                    notes=["Ana posts the track Rain at 6:00.", "Ben sees Rain. He thinks it is an old demo. He deletes it at 7:00."]) + 6
    band(f, [("+ Rain", ANA, "6:00"), ("delete Rain", BEN, "7:00")], "Each card carries the time of the edit. In this app the cards have no id.")
    o["11-in-real-apps-feed-1-two-moves"] = f.svg()

    f = Frame("The two cards reach two copies of the feed in a different order. Each copy keeps the later time", 2, lb)
    two_cols(f, ("Copy 1 of the feed", D.CARA, col_rows([
        ("+ Rain", ANA, "6:00", "added", GRN, "The first card for Rain."),
        ("delete Rain", BEN, "7:00", "removed", RED, "7:00 is later. Rain goes. The delete stays as a grey row.")])),
        ("Copy 2 of the feed", D.CARA, col_rows([
            ("delete Rain", BEN, "7:00", "kept", GREY_ROW, "The copy keeps the delete and its time: a grey row."),
            ("+ Rain", ANA, "6:00", "refused", RED, "6:00 is older than the delete. Nothing changes.")])))
    band(f, [("Rain: 7:00 wins", BEN), ("Sun: kept", GRN)], "For each post, the edit with the later time decides. The order of arrival does not matter.")
    o["11-in-real-apps-feed-2-two-copies"] = f.svg()

    f = Frame("Every copy, and every screen, shows Sun only. Rain is gone, as Ben asked", 3, lb)
    end = [("Sun", N), ("Rain", G)]
    f.y += apps_row(f, [("Ana", end), ("Ben", end)], f.y, name=feed) + 12
    caption(f, "Ana's post is gone. If Ana wanted it back, she must post it again, later.", AMB_TXT, 22, anchor="middle")
    o["11-in-real-apps-feed-3-what-both-see"] = f.svg()
    return o


# ---------------------------------------------------------------- 12 The market
def p12():
    return {"12-the-market-0-title": D.title_card("The market", "Which products keep a set, which rule each one uses, and how sure we are.",
                                                 ["deltas--add-wins", "deltas--last-writer-wins", "newest-whole-wins", "deltas--only-grows"])}


# ---------------------------------------------------------------- 13 Edge cases and recap
def p13():
    o = {"13-edge-cases-and-recap-0-title": D.title_card("Edge cases and recap", "What can still go wrong on our list. Then say it back, and test yourself.",
                                                        ["the-clash", "hidden-row", "deltas--last-writer-wins"])}
    db = ["deltas"]
    f = Frame("Edge case 1: Ben and Cara both add rice. A set shows rice once", 1, db)
    y = f.y + 10
    f.add(D.tchip(30, y, "+ rice Ben#5", BEN, "9:00")[0] + D.tchip(30, y + 50, "+ rice Cara#3", CARA, "9:00")[0])
    f.add(D.arrow(300, y + 42, 380, y + 42))
    s, h = D.phone(400, y - 20, "Every", [("bread", N), ("rice", H)], 240, GREY, title="Every phone")
    f.add(s + D.tick(670, y + 30) + T("one rice row", 740, y + 100, 21, GRN, True, "middle"))
    f.y = y - 20 + h + 14
    caption(f, "A set holds each thing once. Behind the one row, the phone keeps both cards. A bag would show two rows.", INK, 21)
    band(f, [("+ rice Ben#5", BEN), ("+ rice Cara#3", CARA)], "Two adds of one thing are not a clash. Nothing to settle.")
    o["13-edge-cases-and-recap-1-same-add"] = f.svg()

    f = Frame("Edge case 2: Ben deletes rice, then adds it again. His new card stays on every phone", 2, db)
    y = f.y + 6
    for i, (n, t) in enumerate(((1, "Ben deletes rice. His card names the two cards he saw."), (2, "Then he remembers: they need rice. He adds it again."))):
        yy = y + i * 110
        f.add(f'<circle cx="38" cy="{yy+14}" r="14" fill="{INK}"/>' + T(str(n), 38, yy + 21, 18, "#fff", True, "middle"))
        f.add(T(t, 62, yy + 22, 21, BEN, True))
        if n == 1:
            f.add(D.tchip(62, yy + 40, "delete rice Ben#6 (names Ben#5, Cara#3)", BEN, "9:30", 19)[0])
        else:
            f.add(D.seen_card(62, yy + 40, "+ rice Ben#7", "Ana#6, Ben#7, Cara#3", BEN, "9:40", 19)[0])
    f.y = y + 230
    caption(f, "Ben#7 is a new card. The delete card does not name it. Its has-seen list says Ben#7: Ben's cards up to Ben#7. That includes Ben#6, the delete.", INK, 21)
    caption(f, "So every rule keeps it: add wins, remove wins and last writer wins.", GRN, 21)
    band(f, [("removed: Ben#5, Cara#3", RED), ("kept: + rice Ben#7", GRN)],
         "If the add's has-seen list includes the delete, then the add stays. Ben#7's list does.")
    o["13-edge-cases-and-recap-2-delete-then-add"] = f.svg()

    f = Frame("Edge case 3: the delete card for tea reaches Cara before the card that added tea", 3, HB)
    y0 = y = f.y + 4
    TEA, DTEA = "+ tea Ana#7", "delete tea Ben#8 (names Ana#7)"
    steps = ((1, "Cara has no signal. Ana adds tea. Her card reaches Ben, not Cara.", ANA, [(TEA, ANA)]),
             (2, "Ben deletes tea. His delete reaches Ana. Then Ana loses her signal too.", BEN, [(DTEA, BEN)]),
             (3, "Cara's signal comes back. Only Ben can reach her. His outbox sends both cards. Nothing fixes their order: the delete arrives first. Cara keeps a grey row: tea Ana#7.", BEN, []),
             (4, "Then the tea card arrives, late. Cara's phone ignores it.", ANA, [(TEA, ANA, "ignored")]))
    for n, t, col, cards in steps:
        f.add(f'<circle cx="38" cy="{y+14}" r="14" fill="{INK}"/>' + T(str(n), 38, y + 21, 18, "#fff", True, "middle"))
        ts, th = D.lines(t, 62, y - 4, 21, 420, col, True, 26)
        f.add(ts)
        y += th + 8
        for c in cards:
            x = 62
            if c[0].startswith("delete"):
                f.add(D.icon("delete-card", x, y - 3, 34)[0])
                x += 58
            cs, cw = D.chip(x, y, c[0], c[1], 19)
            f.add(cs)
            if len(c) > 2:
                f.add(D.arrow(x + cw + 10, y + 17, x + cw + 40, y + 17, GREY, 3) + T(c[2], x + cw + 50, y + 25, 21, GRN, True))
            y += 44
        y += 12
    rx, rw = 520, 360
    s1, h1 = D.holds(rx, y0, rw, [(TEA, ANA), (DTEA, BEN)], "Ben's outbox, for Cara")
    f.add(s1)
    s2, h2 = D.phone(rx + 50, y0 + h1 + 16, "Cara", [("bread", N), ("rice", N), ("rice Ben#5", HID), ("rice Cara#3", HID), ("tea Ana#7", HID)], 260)
    f.add(s2)
    ny = y0 + h1 + 16 + h2
    f.add(D.lines("Cara never saw tea. The grey row makes her phone ignore the late add.", rx, ny + 2, 20, rw, GREY, True, 25)[0])
    f.y = max(y, ny + 60) + 10
    band(f, [("first: delete tea Ben#8", BEN), ("then: + tea Ana#7, ignored", GRN)],
         "The outbox makes every card arrive. It does not fix the order. Without the grey row, tea would appear on Cara's phone only.")
    o["13-edge-cases-and-recap-3-delete-comes-first"] = f.svg()

    f = Frame("Edge case 4: Cara is offline for a week. The grey rows must wait for her", 4, HB)
    y = f.y + 6
    for i, (who, ok) in enumerate((("Ana", True), ("Ben", True), ("Cara", False))):
        x = 40 + i * 120
        person(f, who, x, y, 44)
        if ok:
            f.add(D.tick(x + 6, y + 70) + T("saw it", x + 22, y + 120, 20, GRN, True, "middle"))
        else:
            f.add(D.use("offline", x - 4, y + 60, 50, 42) + T("not yet", x + 22, y + 120, 20, RED, True, "middle"))
    s, h = D.phone(430, y - 10, "Ana", [("bread", N), ("rice", N), ("rice Ben#5", HID), ("rice Cara#3", HID), ("tea Ana#7", HID)], 260)
    f.add(s)
    f.add(T("cannot go yet", 560, y - 10 + h + 26, 21, RED, True, "middle"))
    f.y = y + h + 40
    caption(f, "A late card from Cara could still be on its way. So every grey row waits, on every phone.", INK, 21)
    caption(f, "When Cara comes back, her phone gets the cards and confirms. Then the cleanup runs.", GRN, 21)
    band(f, [("waiting for: Cara", RED)], "An app could stop waiting after a time limit. Then a very late phone could bring an item back.")
    o["13-edge-cases-and-recap-4-cara-offline"] = f.svg()

    lb = ["deltas--last-writer-wins"]
    f = Frame("Edge case 5: Ben's phone clock runs two hours fast. Last writer wins picks the wrong edit", 5, lb)
    s, h = D.timeline(24, f.y, f.w - 48, 5, 9, [("Ben, really", BEN, 6), ("Ana", ANA, 7), ("Ben's card says", RED, 8)])
    f.add(s)
    f.y += h + 10
    f.y = D.decide(f, [("+ butter Ben#4", BEN, "8:00", "wins", RED, "It really was 6:00. His wrong clock wrote 8:00."),
                       ("delete butter Ana#5 (names Cara#2)", ANA, "7:00", "loses", RED, "Ana bought butter. Her delete looks older.")], card_w=330, res_w=100, why_below=True)
    s, h = D.phone(24, f.y, "Every", [("bread", N), ("butter", H)], 240, GREY, title="Every phone")
    f.add(s)
    f.add(D.lines("Butter stays on the list. Someone buys it a second time.", 300, f.y + 40, 22, 560, RED, True)[0])
    f.y += h + 10
    band(f, [("time on the card: 8:00, wrong", RED)], "Last writer wins trusts the clock on each card. A wrong clock gives a wrong winner.")
    o["13-edge-cases-and-recap-5-wrong-clock"] = f.svg()

    f = Frame("Say it back: the set in four lines", None, [])
    lines_ = ["Send only the change: a card with an id.", "Apply the cards the same way, in any order.",
              "Choose the clash rule on purpose: whose wish wins.", "Keep a grey row per delete, until all phones saw it."]
    h = 70 + len(lines_) * 54 + 10
    f.add(f'<rect x="0" y="0" width="{f.w}" height="{h}" rx="16" fill="{RED}"/>' + T("Say it back:", 32, 46, 24, "#ffe3dc", True))
    for i, t in enumerate(lines_):
        f.add(T(t, 32, 100 + i * 54, 28, "#fff", True))
    f.y = h - 16
    o["13-edge-cases-and-recap-6-say-it-back"] = f.svg()
    return o


def scenes():
    out = {}
    for fn in (p09, p10, p11, p12, p13):
        for k, v in fn().items():
            out[f"{FOLDER}/pictures/src/{k}.svg"] = v
    return out
