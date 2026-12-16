"""Scenes of Part 1 (The idea), chapters 04 (The clock) and 05 (Same is not right): one picture per frame.

The story goes on from chapter 03: every phone shows bread, milk, eggs and holds "+ milk Ana#1" and "+ eggs Ben#1".
Then Ana adds milk again (she needs more for a cake): "+ milk Ana#2". Ben buys the milk he sees and deletes it:
"delete milk Ben#2 (names Ana#1)". Every card has its own id (writer's name, writer's next number); a delete card
also names the ids it removes. Ben#1 is his eggs, so his delete is Ben#2.
Times: chapter 04 pages 01-02 and chapter 05: Ana 6:00, Ben 7:00, Cara (jam, chapter 05 only) 8:00.
Page 04.03: Ben deletes at 6:30 but his clock runs one hour fast (card says 7:30); Ana adds at 7:00.
Page 04.04: counter clock; case 1 Ana saw the delete (count 3 beats 2), case 2 a tie (count 2 = count 2).
Page 04.05: walks the case 2 tie to the end; the tie-break compares the cards' own ids, Ana#2 before Ben#2.
scenes() returns {path from the book root: svg text}.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from components import draw as D  # noqa: E402
from components.draw import ANA, BEN, CARA, GRN, RED, GREY, INK, AMB, AMB_TXT, T, Frame  # noqa: E402
from scenes.part1 import band, caption, place_row  # noqa: E402

PART = "1-the-idea"
C4, C5 = PART + "/04-the-clock", PART + "/05-same-is-not-right"
N, H, G = "n", "h", "g"
START = [("bread", N), ("milk", N), ("eggs", N)]
NO_MILK = [("bread", N), ("eggs", N)]
BASE = [("+ milk Ana#1", ANA), ("+ eggs Ben#1", BEN)]
A2 = "+ milk Ana#2"
DEL = "delete milk Ben#2 (names Ana#1)"
JAM = "+ jam Cara#1"


def notes_above(f, xs, notes, w=220):
    """Short coloured lines above each phone. notes: (text, colour). Returns the height used."""
    hmax = 0
    for x, (t, c) in zip(xs, notes):
        s, h = D.lines(t, x + w / 2, f.y, 20, w, c, True, 24, "middle")
        f.add(s)
        hmax = max(hmax, h)
    f.y += hmax + 8


def phone_xs(n=3, w=220, gap=70):
    x0 = (D.W - (n * w + (n - 1) * gap)) / 2
    return [x0 + i * (w + gap) for i in range(n)]


def count_chip(x, y, t, col, n, px=20):
    """A card with its counter clock number: pill, then a dark box 'count n'. Returns (svg, width)."""
    s, w = D.chip(x, y, t, col, px)
    lab = f"count {n}"
    bw = D.tw(lab, px) + 22
    s += (f'<rect x="{x+w+8:.0f}" y="{y:.0f}" width="{bw:.0f}" height="34" rx="8" fill="#fff" stroke="{INK}" stroke-width="3"/>'
          + T(lab, x + w + 8 + bw / 2, y + 24, px, INK, True, "middle"))
    return s, w + 8 + bw


def count_rows(f, rows):
    """Cards with counts, and what each phone does. rows: (card text, colour, count, result, result colour, why)."""
    cw = max(count_chip(0, 0, t, c, n)[1] for t, c, n, *_ in rows)
    for t, c, n, res, rc, why in rows:
        f.add(count_chip(24, f.y, t, c, n)[0])
        rx = 24 + cw + 20
        f.add(D.arrow(rx, f.y + 17, rx + 30, f.y + 17, GREY, 3) + D.chip(rx + 40, f.y, res, rc, 20, 100)[0])
        s, h = D.lines(why, 24, f.y + 44, 20, f.w - 48, INK, True, 24)
        f.add(s)
        f.y += 44 + h + 12


def arrivals(f, rows, times=None):
    """The order cards arrive on each phone. rows: (who, [card text, card text], why). The second card is the last."""
    cols = {A2: ANA, DEL: BEN}
    for who, cards, why in rows:
        col = D.PEOPLE[who]
        f.add(D.icon(who.lower(), 24, f.y, 36)[0] + T(who + "'s phone gets:", 68, f.y + 25, 21, col, True))
        f.y += 42
        y0 = f.y
        for k, t in enumerate(cards):
            s, w = D.tchip(130, f.y + 6, t, cols[t], times[t] if times else None)
            if k == 1:
                f.add(D.panel(62, f.y, w + 80, 46, AMB, "#fff6e0", sw=3, rx=12))
            f.add(T("first" if k == 0 else "last", 72, f.y + 30, 20, GREY if k == 0 else AMB_TXT, True) + s)
            f.y += 50
        widest = max(130 + D.tchip(0, 0, t, cols[t], times[t] if times else None)[1] + 10 for t in cards)
        if widest + 20 > 596:  # long cards: the reason goes under them, full width
            s, h = D.lines(why, 72, f.y + 2, 20, f.w - 96, GREY, True, 24)
            f.add(s)
            f.y += h + 14
            continue
        s, h = D.lines(why, 596, y0 - 4, 20, f.w - 612, GREY, True, 24)
        f.add(s)
        f.y = max(f.y, y0 + h) + 14


ORDER = [("Ana", [A2, DEL], "Her own card is first: she made it. Ben's card comes when her phone is back online."),
         ("Ben", [DEL, A2], "His own card is first. Ana's card comes when her phone is back online."),
         ("Cara", [DEL, A2], "Ben's phone was back online first, so his card came first. Ana's card came after.")]


def per_phone(f, rows):
    """What each phone decides. rows: (who, card, card colour, time, result, result colour, why)."""
    for who, t, c, tm, res, rc, why in rows:
        col = D.PEOPLE[who]
        f.add(D.icon(who.lower(), 24, f.y, 36)[0] + T(who + "'s phone", 68, f.y + 25, 21, col, True))
        x = 236
        if x + D.tchip(0, 0, t, c, tm)[1] + 54 + D.tw(res, 20) + 30 > f.w - 20:  # too wide: the card goes on its own line
            f.y += 44
            x = 68
        s, w = D.tchip(x, f.y + 2, t, c, tm)
        f.add(s + D.arrow(x + w + 14, f.y + 19, x + w + 44, f.y + 19, GREY, 3))
        f.add(D.chip(x + w + 54, f.y + 2, res, rc, 20)[0])
        s, h = D.lines(why, x, f.y + 42, 20, f.w - x - 24, INK, True, 24)
        f.add(s)
        f.y += 50 + h + 12


def verdict(f, text, ok):
    col, fill = (GRN, "#e9f7ec") if ok else (RED, "#fdecea")
    f.add(D.panel(90, f.y, 720, 60, col, fill, sw=3) + T(text, 450, f.y + 39, 23, col, True, "middle"))
    f.y += 74


def end_row(f, rows3):
    h, xs = place_row(f, [(p, r, False, None) for p, r in zip(("Ana", "Ben", "Cara"), rows3)], f.y)
    f.y += h + 12
    return xs


# ---------------------------------------------------------------- chapter 04
def counter_tie(step=None):
    """04.04 frame 6. step: the 15-minute path, with its step number in the circle and no pointers to other pages."""
    f = Frame("Case 2: Ana was offline and never saw Ben's delete card. Her card also gets 2. A tie", step or 6, ["deltas--last-writer-wins"])
    f.y += 6
    f.add(D.icon("ana", 24, f.y, 36)[0] + T("Ana's phone has seen only count 1. 1 + 1 = 2", 72, f.y + 25, 21, ANA, True))
    f.y += 56
    f.add(count_chip(72, f.y, A2, ANA, 2)[0])
    f.y += 40
    f.add(T("=", 150, f.y + 34, 44, AMB_TXT, True, "middle"))
    f.y += 50
    f.add(D.icon("ben", 24, f.y, 36)[0] + T("Ben's phone had also seen only count 1. 1 + 1 = 2" if step else "Ben's phone gave its card count 2, in frame 2", 72, f.y + 25, 21, BEN, True))
    f.y += 50
    f.add(count_chip(72, f.y, DEL, BEN, 2)[0])
    f.y += 56
    caption(f, "Neither phone saw the other card. The counter cannot say which came first.", AMB_TXT, 22, anchor="left")
    band(f, [("count 2 = count 2", AMB_TXT)], "Two edits made offline, each without seeing the other, can get the same count."
         + ("" if step else " Page 05 walks this tie to the end."))
    return f.svg()


def ch04():
    cb, lb, tb = ["the-clash"], ["deltas--last-writer-wins"], ["tie-break"]
    o = {"README-0-title": D.title_card("Chapter 04: The clock", "Two cards about the same milk. Which one counts?", ["the-clash", "deltas--last-writer-wins", "tie-break"]),
         "01-last-to-arrive-0-title": D.title_card("A broken version: last to arrive wins", "Each phone follows the last card it got.", cb),
         "02-time-stamps-0-title": D.title_card("A time stamp on each card", "Each card says when the edit was made.", lb),
         "03-wrong-clocks-0-title": D.title_card("When phone clocks are wrong", "A phone clock can run fast or slow.", lb),
         "04-other-clocks-0-title": D.title_card("Other clocks", "A counter clock cannot run fast or slow. But it can tie.", lb),
         "05-a-tie-0-title": D.title_card("A tie: the same time", "Two cards with the same count. The lower id wins.", tb)}

    # ---- 01 last to arrive
    f = Frame("Offline, Ana adds milk again and Ben deletes milk. Cara makes no change", 1, cb)
    xs = phone_xs()
    notes_above(f, xs, [("offline: needs more milk for a cake", ANA), ("offline: buys the milk, taps the trash can", BEN), ("online, at home: no change", CARA)])
    h, _ = place_row(f, [("Ana", START, True, [(A2, ANA)]), ("Ben", NO_MILK, True, [(DEL, BEN)]), ("Cara", START, False, [])], f.y)
    f.y += h + 10
    band(f, [(A2, ANA), (DEL, BEN)], "Two cards about one item: milk. Each waits in its outbox. No card carries a time yet.")
    o["01-last-to-arrive-1-who-has-what"] = f.svg()

    f = Frame("The phones come back online. The two cards arrive in a different order on each phone", 2, cb)
    f.y += 6
    arrivals(f, ORDER)
    band(f, [("Ana: delete last", BEN), ("Ben: add last", ANA), ("Cara: add last", ANA)],
         "A phone with no signal cannot send. So Ben's card waited in his outbox until Ana's phone was back.")
    o["01-last-to-arrive-2-cards-arrive"] = f.svg()

    f = Frame("Each phone follows the last card it got about milk", 3, cb)
    f.y += 6
    per_phone(f, [("Ana", DEL, BEN, None, "milk goes", RED, "The delete card came last, so Ana's phone removes milk."),
                  ("Ben", A2, ANA, None, "milk back", GRN, "Ana's add card came last, so Ben's phone shows milk again."),
                  ("Cara", A2, ANA, None, "milk back", GRN, "The delete came first and removed milk. Ana's add card came last, so milk comes back.")])
    band(f, [("the last card decides", AMB_TXT)], "In this chapter a phone reads each card only as milk on or milk off. It does not look at which milk card a delete names.")
    o["01-last-to-arrive-3-each-phone-decides"] = f.svg()

    f = Frame("Now the phones show different lists. Ana lost her milk. Ben and Cara have milk back", 4, cb)
    end_row(f, [[("bread", N), ("eggs", N), ("milk", G)], [("bread", N), ("eggs", N), ("milk", H)], [("bread", N), ("eggs", N), ("milk", H)]])
    verdict(f, "different lists: arrival order decided", False)
    caption(f, "Each person sees the other person's wish, not their own.", RED, 22)
    o["01-last-to-arrive-4-different-lists"] = f.svg()

    # ---- 02 time stamps
    TIMES = {A2: "6:00", DEL: "7:00"}
    f = Frame("Each phone writes the time of the edit on the card: Ana at 6:00, Ben at 7:00", 1, lb)
    s, h = D.timeline(24, f.y, f.w - 48, 5, 8, [("Ana adds milk", ANA, 6), ("Ben deletes milk", BEN, 7)])
    f.add(s)
    f.y += h + 14
    f.add(D.icon("ana", 24, f.y, 36)[0] + D.tchip(72, f.y + 2, A2, ANA, "6:00")[0])
    f.y += 50
    f.add(D.icon("ben", 24, f.y, 36)[0] + D.tchip(72, f.y + 2, DEL, BEN, "7:00")[0])
    f.y += 56
    band(f, [("the time of the edit", INK)], "The phone reads its own clock when the person taps. It writes that time on the card.")
    o["02-time-stamps-1-the-times"] = f.svg()

    f = Frame("The cards arrive in the same odd order as on page 01. Now each card carries its time", 2, lb)
    f.y += 6
    arrivals(f, ORDER, TIMES)
    band(f, [(A2, ANA, "6:00"), (DEL, BEN, "7:00")], "Every phone ends up with the same two cards and the same two times.")
    o["02-time-stamps-2-cards-arrive"] = f.svg()

    f = Frame("Each phone compares the times, not the arrival order. 7:00 is later, so Ben's delete wins", 3, lb)
    f.y += 6
    per_phone(f, [("Ana", DEL, BEN, "7:00", "milk goes", RED, "7:00 is later than 6:00. The delete card wins."),
                  ("Ben", DEL, BEN, "7:00", "milk goes", RED, "Ana's card came last, but its time 6:00 is earlier. Arrival order does not count now."),
                  ("Cara", DEL, BEN, "7:00", "milk goes", RED, "Same as Ben's phone: 7:00 is later than 6:00.")])
    band(f, [("the later time decides", INK)], "Every phone sees the same two times. So every phone picks the same card.")
    o["02-time-stamps-3-each-phone-decides"] = f.svg()

    f = Frame("All three phones show bread and eggs. They agree", 4, lb)
    end_row(f, [[("bread", N), ("eggs", N), ("milk", G)], NO_MILK, [("bread", N), ("eggs", N), ("milk", G)]])
    verdict(f, "same list on every phone", True)
    caption(f, "This rule has a name: last writer wins.", INK, 22)
    o["02-time-stamps-4-the-end"] = f.svg()

    # ---- 03 wrong clocks
    f = Frame("Ben's phone clock runs one hour fast. At 6:30 he deletes milk. His card says 7:30", 1, lb)
    y = f.y + 6
    for x, head, t, col in ((60, "the real time", "6:30", GRN), (480, "Ben's phone clock", "7:30", RED)):
        f.add(D.panel(x, y, 360, 90, col, "#fff", sw=3))
        f.add(D.use("clock", x + 20, y + 20, 50, 50) + T(head, x + 90, y + 38, 21, GREY, True) + T(t, x + 90, y + 74, 30, col, True))
    f.y = y + 108
    for who, act, card, col, tm, note in (("Ben", "6:30: Ben deletes milk", DEL, BEN, "7:30", "his clock writes 7:30"),
                                          ("Ana", "7:00: Ana adds milk again", A2, ANA, "7:00", "her clock is right")):
        f.add(D.icon(who.lower(), 24, f.y, 36)[0] + T(act, 72, f.y + 25, 21, col, True))
        s, w = D.tchip(72, f.y + 40, card, col, tm)
        f.add(s + T(note, 72 + w + 24, f.y + 64, 20, RED if who == "Ben" else GRN, True))
        f.y += 94
    band(f, [(DEL, BEN, "7:30"), (A2, ANA, "7:00")], "Ben really deleted first. Ana really added after him. Both phones are offline.")
    o["03-wrong-clocks-1-a-fast-clock"] = f.svg()

    f = Frame("What really happened, and what the cards say. The two orders are opposite", 2, lb)
    f.add(T("What really happened", 24, f.y + 22, 22, GRN, True))
    f.y += 26
    s, h = D.timeline(24, f.y, f.w - 48, 6, 8, [("Ben 6:30", BEN, 6.5), ("Ana 7:00", ANA, 7)])
    f.add(s)
    f.y += h + 14
    f.add(T("What the cards say", 24, f.y + 22, 22, RED, True))
    f.y += 26
    s, h = D.timeline(24, f.y, f.w - 48, 6, 8, [("Ana 7:00", ANA, 7), ("Ben 7:30", BEN, 7.5)])
    f.add(s)
    f.y += h + 10
    band(f, [(A2, ANA, "7:00"), (DEL, BEN, "7:30")], "The phones never see the real time. They see only the times on the cards.")
    o["03-wrong-clocks-2-two-orders"] = f.svg()

    f = Frame("Each phone compares the times on the cards. 7:30 is later, so Ben's delete wins", 3, lb)
    f.y += 6
    f.y = D.decide(f, [(DEL, BEN, "7:30", "wins", RED, "It was really 6:30. Ben's fast clock wrote 7:30."),
                       (A2, ANA, "7:00", "loses", RED, "It was really the later edit. Its time looks earlier.")], card_w=330, res_w=100)
    band(f, [("every phone: delete wins", BEN)], "Every phone picks the same card. It is the wrong card.")
    o["03-wrong-clocks-3-each-phone-decides"] = f.svg()

    f = Frame("All phones show bread and eggs. They agree, but Ana's later milk is lost", 4, lb)
    end_row(f, [[("bread", N), ("eggs", N), ("milk", G)], NO_MILK, [("bread", N), ("eggs", N), ("milk", G)]])
    verdict(f, "same list, but the wrong edit won", False)
    caption(f, "Ana added milk after Ben's delete. Her milk should stay. It is gone.", RED, 21)
    o["03-wrong-clocks-4-the-end"] = f.svg()

    # ---- 04 other clocks
    f = Frame("A counter clock: each card gets a count, one more than the highest count the phone has seen", 1, lb)
    f.y += 10
    for k, n in enumerate((1, 2, 3)):
        x = 250 + k * 150
        f.add(f'<rect x="{x}" y="{f.y}" width="80" height="80" rx="12" fill="#fff" stroke="{INK}" stroke-width="4"/>'
              + T(str(n), x + 40, f.y + 54, 36, INK, True, "middle"))
        if k < 2:
            f.add(D.arrow(x + 90, f.y + 40, x + 140, f.y + 40, GREY, 4) + T("+1", x + 115, f.y + 28, 20, GREY, True, "middle"))
    f.y += 100
    for line, col in (("It is one number. It never reads the time of day.", INK),
                      ("So it cannot run fast or slow, as a phone clock can on page 03.", GRN)):
        caption(f, line, col, 22)
    band(f, [("count: highest seen + 1", INK)], "The phones compare counts as they compared times: the higher count wins. This is a Lamport clock.")
    o["04-other-clocks-1-counter-clock"] = f.svg()

    f = Frame("Counter clock: Ben deletes milk. His card gets one more than the highest number his phone has seen", 2, lb)
    f.y += 6
    f.add(D.panel(24, f.y, 852, 104, CARA, D.TEAL_FILL, sw=2, rx=10) + T("Ben's phone has seen", 40, f.y + 30, 21, CARA, True))
    f.add(count_chip(40, f.y + 50, "+ milk Ana#1", ANA, 1)[0] + count_chip(360, f.y + 50, "+ eggs Ben#1", BEN, 1)[0])
    f.add(T("highest: 1", 790, f.y + 74, 22, INK, True, "middle"))
    f.y += 112
    f.add(D.arrow(450, f.y, 450, f.y + 34, GREY, 4) + T("Ben deletes milk: 1 + 1 = 2", 480, f.y + 26, 21, BEN, True))
    f.y += 44
    s1, w1 = count_chip(0, 0, DEL, BEN, 2)
    f.add(count_chip(450 - w1 / 2, f.y, DEL, BEN, 2)[0])
    f.y += 50
    band(f, [("new card: highest seen + 1", INK)], "The count is a new number, not the #number of the id. It counts every card the phone has seen.")
    o["04-other-clocks-2-ben-counts"] = f.svg()

    f = Frame("Case 1, step 1: all phones are online. Ben's delete card reaches Ana and Cara. Milk leaves every screen", 3, lb)
    f.y += 6
    f.add(T("The card that travels:", 24, f.y + 25, 21, INK, True) + count_chip(300, f.y, DEL, BEN, 2)[0])
    f.y += 50
    f.y += D.phones_row(f, [("Ana", [("bread", N), ("eggs", N), ("milk", G)]), ("Ben", NO_MILK), ("Cara", [("bread", N), ("eggs", N), ("milk", G)])],
                        f.y, 220, 70, notes=["gets it: milk goes", "his own card", "gets it: milk goes"]) + 10
    band(f, [("Ana's phone has now seen count 2", ANA)], "Every phone applies the delete. Milk Ana#1 is gone on all three.")
    o["04-other-clocks-3-case1-delete-arrives"] = f.svg()

    f = Frame("Case 1, step 2: Ana sees milk is gone. She needs more milk for a cake, so she adds milk again. Her card gets count 3", 4, lb)
    f.y += 6
    f.add(D.icon("ana", 24, f.y, 36)[0] + T("Ana's phone has seen count 2. 2 + 1 = 3", 72, f.y + 25, 21, ANA, True))
    f.y += 50
    f.add(count_chip(72, f.y, A2, ANA, 3)[0])
    f.y += 52
    s, h = D.phone(340, f.y, "Ana", [("bread", N), ("eggs", N), ("milk", H)], 220)
    f.add(s)
    f.y += h + 10
    band(f, [("seen it, so later", GRN)], "If a phone saw a card, then its next card always gets a higher count.")
    o["04-other-clocks-4-case1-ana-adds"] = f.svg()

    f = Frame("Case 1, step 3: Ana's card reaches Ben and Cara. 3 is more than 2, so Ana's add wins. Milk comes back", 5, lb)
    f.y += 6
    count_rows(f, [(A2, ANA, 3, "wins", GRN, "3 is more than 2. Ana made this card after she saw Ben's delete."),
                   (DEL, BEN, 2, "loses", RED, "2 is less than 3.")])
    f.y += 6
    end_row(f, [[("bread", N), ("eggs", N), ("milk", H)]] * 3)
    verdict(f, "same list on every phone, and the right edit won", True)
    o["04-other-clocks-5-case1-the-end"] = f.svg()

    o["04-other-clocks-6-case2-a-tie"] = counter_tie()

    # ---- 05 a tie (the case 2 tie of page 04)
    f = Frame("Page 04, case 2: Ana's card and Ben's card both have count 2. Neither is later", 1, tb)
    f.y += 10
    f.add(D.icon("ana", 40, f.y, 40)[0] + T("Ana, offline", 92, f.y + 28, 21, ANA, True))
    f.y += 50
    f.add(count_chip(40, f.y, A2, ANA, 2)[0])
    f.y += 50
    f.add(T("=", 120, f.y + 34, 44, AMB_TXT, True, "middle"))
    f.y += 50
    f.add(D.icon("ben", 40, f.y, 40)[0] + T("Ben, online", 92, f.y + 28, 21, BEN, True))
    f.y += 50
    f.add(count_chip(40, f.y, DEL, BEN, 2)[0])
    f.y += 52
    caption(f, "The same count on both cards. \"The higher count wins\" cannot pick one.", AMB_TXT, 22)
    band(f, [(A2, ANA), (DEL, BEN)], "Each card has its own id: Ana#2 and Ben#2. The tie-break will use them.")
    o["05-a-tie-1-same-time"] = f.svg()

    f = Frame("Before Ana is back: Ben's delete card reaches Cara, and milk leaves Cara's screen", 2, tb)
    f.y += D.phones_row(f, [("Ana", START), ("Ben", NO_MILK), ("Cara", NO_MILK)], f.y, 220, 70,
                        holds_cards=[[(A2, ANA)], [(DEL, BEN)], [(DEL, BEN)]], notes=["offline", "his own card", "got Ben's card"]) + 10
    band(f, [("each phone so far: one card", INK)], "Ana's phone shows milk: her own card. Ben's and Cara's phones show no milk: Ben's card.")
    o["05-a-tie-2-cards-travel"] = f.svg()

    f = Frame("Ana is back. Each phone now holds both cards, with count 2 each. Each phone compares the two ids", 3, tb)
    f.y += 6
    f.add(T("compare the ids:", 24, f.y + 26, 22, INK, True))
    c1, cw1 = D.chip(250, f.y + 2, "1st: Ana#2", ANA, 21)
    lab = "A comes before B"
    f.add(c1 + T(lab, 250 + cw1 + 20, f.y + 27, 21, GREY, True) + D.chip(250 + cw1 + 40 + D.tw(lab, 21), f.y + 2, "2nd: Ben#2", BEN, 21)[0])
    f.y += 58
    count_rows(f, [(A2, ANA, 2, "wins", GRN, "Same count. Its id, Ana#2, sorts first."),
                   (DEL, BEN, 2, "loses", RED, "Same count. Its id, Ben#2, sorts after Ana#2.")])
    band(f, [("tie-break: the lowest id wins", INK)],
         "Every card carries its own id, with its writer's name. Every phone compares the same two ids.")
    o["05-a-tie-3-sort-the-names"] = f.svg()

    f = Frame("Every phone shows bread, milk and eggs. They agree", 4, tb)
    end_row(f, [START, [("bread", N), ("milk", H), ("eggs", N)], [("bread", N), ("milk", H), ("eggs", N)]])
    verdict(f, "same list on every phone", True)
    caption(f, "Milk comes back on Ben's and Cara's phones. Ana's card won only because A comes before B. The rule is fixed, not fair.", INK, 21)
    o["05-a-tie-4-the-end"] = f.svg()
    return {f"{C4}/pictures/src/{k}.svg": v for k, v in o.items()}


# ---------------------------------------------------------------- chapter 05
END_LWW = [("bread", N), ("eggs", N), ("jam", N), ("milk", G)]


def thought(x, y, w, h, col, text):
    """A thought bubble: a rounded box with two small circles under it."""
    s = D.panel(x, y, w, h, col, "#fff", sw=3, rx=26)
    s += f'<circle cx="{x+40}" cy="{y+h+12}" r="8" fill="#fff" stroke="{col}" stroke-width="3"/>'
    s += f'<circle cx="{x+28}" cy="{y+h+30}" r="5" fill="#fff" stroke="{col}" stroke-width="3"/>'
    return s + D.lines(text, x + w / 2, y + 8, 21, w - 28, col, True, 26, "middle")[0]


def three_rules(path=False):
    """05.03 frame 1. path=True: the 15-minute path, which has no page 01 and calls the has-seen list a version vector."""
    f = Frame("The same three cards, settled by three rules. What each rule does with the two milk cards, and the end", None, [])
    f.add(T("Every phone holds the three cards of step 6." if path else "Every phone holds the same three cards as on page 01.", 24, f.y + 24, 20, GREY, True))
    f.y += 44
    rules = (("deltas--add-wins", "The delete card removes only what it names.",
              [("milk Ana#1", "removed", RED), ("milk Ana#2", "kept", GRN)], True),
             ("deltas--remove-wins", ("A delete also removes every milk add whose version vector (has seen) does not include it." if path else
                                     "A delete also removes every milk add whose has-seen list does not include it.") + " Ana#2 has seen Ben#1, not Ben#2.",
              [("milk Ana#1", "removed", RED), ("milk Ana#2", "removed", RED)], False),
             ("deltas--last-writer-wins", "For milk, the later card decides: 7:00.",
              [("milk Ana#1", "removed", RED), ("milk Ana#2", "removed", RED)], False))
    ph = D.phone_h(4)
    for bid, line, dec, keep in rules:
        f.add(D.panel(16, f.y, f.w - 32, ph + 66, D.LIGHT, "#fff", sw=2))
        f.add(D.badge(bid, 30, f.y + 12, 20)[0])
        ls, lh = D.lines(line, 30, f.y + 60, 21, 560, INK, True, 26)
        f.add(ls)
        yy = f.y + max(110, 60 + lh + 8)
        for t, res, rc in dec:
            if bid == "deltas--remove-wins" and t == "milk Ana#2":
                cs, cw, ch = D.seen_card(30, yy, "+ " + t, "Ana#2, Ben#1", ANA)
                f.add(cs + D.arrow(cw + 42, yy + 29, cw + 74, yy + 29, GREY, 3) + D.chip(cw + 86, yy + 12, res, rc, 20, 130)[0])
                yy += ch + 12
                continue
            f.add(D.chip(30, yy, "+ " + t, ANA, 20, 170)[0] + D.arrow(212, yy + 17, 244, yy + 17, GREY, 3) + D.chip(256, yy, res, rc, 20, 130)[0])
            yy += 46
        f.add(T("jam kept", 30, yy + 26, 20, CARA, True))
        rows = [("bread", N), ("eggs", N), ("jam", N), ("milk", H if keep else G)]
        px, py = f.w - 32 - 240, f.y + 54
        s, _ = D.phone(px, py, "Every", rows, 240, GREY, title="Every phone")
        f.add(s + f'<rect x="{px+6}" y="{py+50+3*D.ROW_H-5}" width="228" height="{D.ROW_H+2}" rx="10" fill="none" stroke="{AMB}" stroke-width="4"/>')
        f.y += ph + 80
    caption(f, "The amber box marks the only row that differs: milk.", AMB_TXT, 21)
    return f.svg()


def ch05():
    sb = ["same-is-not-right"]
    o = {"README-0-title": D.title_card("Chapter 05: Same is not right", "All phones can agree on a list that nobody wanted.",
                                        ["same-is-not-right", "deltas--add-wins", "deltas--remove-wins", "deltas--last-writer-wins"]),
         "01-agree-but-wrong-0-title": D.title_card("All phones agree on a wrong list", "Same on every phone. But Ana's wish is lost.", sb),
         "02-what-each-meant-0-title": D.title_card("What each person meant", "Each person had a reason. The cards show part of it.", sb),
         "03-a-rule-is-a-choice-0-title": D.title_card("A rule is a choice", "The same clash, three rules. Each rule picks an ending.",
                                                        ["deltas--add-wins", "deltas--remove-wins", "deltas--last-writer-wins"])}

    f = Frame("All three phones show bread, milk and eggs. Then all three go offline", 1, sb)
    f.y += D.phones_row(f, [(p, START) for p in ("Ana", "Ben", "Cara")], f.y, 220, 70, offline=True, holds_cards=[BASE] * 3) + 10
    band(f, BASE, "Every phone holds the same two cards, from chapter 03.")
    o["01-agree-but-wrong-1-who-has-what"] = f.svg()

    f = Frame("Offline, each person makes one change. Each change makes one card", 2, sb)
    for who, act, card, tm in (("Ana", "6:00. We ran out. Ana needs milk for a cake. She adds milk again.", A2, "6:00"),
                               ("Ben", "7:00. Ben is in the shop. He buys the milk he sees. He deletes milk.", DEL, "7:00"),
                               ("Cara", "8:00. Cara adds jam.", JAM, "8:00")):
        col = D.PEOPLE[who]
        ts, th = D.lines(act, 96, f.y + 14, 21, 290, col, True, 25)
        rh = max(96, th + 34)
        f.add(D.panel(24, f.y, f.w - 48, rh, col, "#fff", sw=3) + ts)
        f.add(D.icon(who.lower(), 36, f.y + rh / 2 - 26, 46)[0])
        x = 396
        if who == "Ben":
            f.add(D.icon("delete-card", x - 14, f.y + rh / 2 - 20, 40)[0])
        cs, _, ch = D.tchip_fit(x + 46, f.y, card, col, tm, 20, f.w - 44 - (x + 46))
        f.add(D.tchip_fit(x + 46, f.y + rh / 2 - ch / 2, card, col, tm, 20, f.w - 44 - (x + 46))[0])
        f.y += rh + 12
    band(f, [(A2, ANA, "6:00"), (DEL, BEN, "7:00"), (JAM, CARA, "8:00")],
         "Ben's delete card names only the milk he saw, Ana#1. He never saw Ana#2.")
    o["01-agree-but-wrong-2-three-changes"] = f.svg()

    f = Frame("The cards travel to every phone. Each phone uses last writer wins, from chapter 04", 3, sb + ["deltas--last-writer-wins"])
    s, h = D.timeline(24, f.y, f.w - 48, 5, 9, [("Ana", ANA, 6), ("Ben", BEN, 7), ("Cara", CARA, 8)])
    f.add(s)
    f.y += h + 10
    f.y = D.decide(f, [(A2, ANA, "6:00", "loses", RED, "It touches milk at 6:00. Ben's card is later."),
                       (DEL, BEN, "7:00", "wins", GRN, "It touches milk at 7:00. That is later, so milk goes."),
                       (JAM, CARA, "8:00", "kept", GRN, "Only this card touches jam. No clash.")], card_w=290, res_w=110)
    band(f, [("milk: 7:00 wins", BEN), ("jam: kept", CARA)], "Every phone sees the same three times, so every phone decides the same.")
    o["01-agree-but-wrong-3-each-phone-decides"] = f.svg()

    f = Frame("All three phones show bread, eggs and jam. They agree. But Ana wanted milk", 4, sb)
    end_row(f, [END_LWW, END_LWW, END_LWW])
    for i, (nm, t, col) in enumerate((("Ana meant:", "keep milk", ANA), ("Ben meant:", "no old milk", BEN), ("Cara meant:", "add jam", CARA))):
        x = 24 + i * 288
        f.add(D.panel(x, f.y, 270, 96, col, "#fff", sw=3) + T(nm, x + 18, f.y + 36, 21, col, True) + T(t, x + 18, f.y + 76, 26, INK, True))
        ok = i != 0
        f.add((D.tick(x + 220, f.y + 56) if ok else D.cross(x + 222, f.y + 40)))
    f.y += 110
    f.add(T("same", 250, f.y + 46, 44, GRN, True, "middle") + T("≠", 450, f.y + 50, 56, RED, True, "middle") + T("right", 650, f.y + 46, 44, RED, True, "middle"))
    f.y += 70
    caption(f, "All three phones agree. The rule chose whose wish wins.", INK, 22)
    o["01-agree-but-wrong-4-same-is-not-right"] = f.svg()

    # ---- 02 what each meant
    f = Frame("What each person meant, next to the card each phone sent", None, sb)
    f.y += 4
    rows = (("Ana", "We ran out. I need milk for the cake.", (A2, ANA, "6:00"), "A new milk, with a new id: Ana#2."),
            ("Ben", "I bought this milk. Take it off.", (DEL, BEN, "7:00"), "It names only the milk Ben saw: Ana#1."),
            ("Cara", "We need jam.", (JAM, CARA, "8:00"), "A new item. Nobody else touched jam."))
    for who, meant, card, tells in rows:
        col = D.PEOPLE[who]
        f.add(D.icon(who.lower(), 24, f.y + 34, 46)[0] + T(who, 47, f.y + 108, 20, col, True, "middle"))
        f.add(thought(90, f.y, 290, 82, col, meant))
        f.add(D.arrow(392, f.y + 41, 426, f.y + 41, GREY, 3))
        cs, _, ch = D.tchip_fit(438, f.y + 4, card[0], card[1], card[2], 20, f.w - 458)
        f.add(cs + D.lines(tells, 438, f.y + ch + 12, 20, 430, INK, True, 24)[0])
        f.y += 140
    f.add(D.panel(24, f.y, f.w - 48, 96, AMB, "#fff6e0", sw=3))
    f.add(D.lines("Ben's card did not say no milk at all. It said: not Ana#1. Last writer wins read only the times, so it removed Ana#2 too.",
                  44, f.y + 10, 21, f.w - 88, AMB_TXT, True, 26)[0])
    f.y += 108
    o["02-what-each-meant-1-the-wishes"] = f.svg()

    # ---- 03 a rule is a choice
    o["03-a-rule-is-a-choice-1-three-rules"] = three_rules()

    f = Frame("The three endings side by side. Add wins keeps Ana's milk. The other two rules lose it", None, [])
    pw, gap = 240, 45
    x0 = (f.w - (3 * pw + 2 * gap)) / 2
    y = f.y + 4
    for i, (name, keep, col) in enumerate((("Add wins", True, GRN), ("Remove wins", False, RED), ("Last writer wins", False, "#0b7285"))):
        x = x0 + i * (pw + gap)
        rows = [("bread", N), ("eggs", N), ("jam", N), ("milk", H if keep else G)]
        s, h = D.phone(x, y, "", rows, pw, col, title=name)
        f.add(s + f'<rect x="{x+6}" y="{y+50+3*D.ROW_H-5}" width="{pw-12}" height="{D.ROW_H+2}" rx="10" fill="none" stroke="{AMB}" stroke-width="4"/>')
        f.add(D.lines("Ana's wish kept" if keep else "Ana's wish lost", x + pw / 2, y + h + 4, 21, pw, GRN if keep else RED, True, 26, "middle")[0])
    f.y = y + D.phone_h(4) + 46
    caption(f, "Each column is the same on all three phones. The team picks which column it wants.", INK, 21)
    o["03-a-rule-is-a-choice-2-three-endings"] = f.svg()
    return {f"{C5}/pictures/src/{k}.svg": v for k, v in o.items()}


def scenes():
    out = {}
    for fn in (ch04, ch05):
        out.update(fn())
    return out
