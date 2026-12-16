"""Scenes of the 15-minute path (0-start-here/05-the-15-minute-path.md).

The path reuses pictures of the book. Some of those carry text that points to other pages ("page 02", "frame 2")
or a frame number that a reader takes for a step number. So the path gets its own variants of those pictures:
the same scene, drawn with a flag that drops the page pointers, and with the path's step number in the frame circle.
The book's own pictures stay as they are. Steps 3 and 5 use the book's pictures unchanged: they need no variant.
scenes() returns {path from the book root: svg text}.
"""
from components import draw as D
from scenes import part1, part1b, set10, set10b

FOLDER = "0-start-here/pictures/src/"
NAME = "05-the-15-minute-path-"


def scenes():
    s10 = set10.scenes()
    s10b = set10b.scenes()
    clash = s10["3-the-structures/10-set/pictures/src/05-the-clash-4-the-clash.svg"]
    late = s10b["3-the-structures/10-set/pictures/src/10-deletes-4-with-and-without.svg"]
    pics = {
        "1-the-copies-drift-apart": part1.two_lists(step=1),
        "2-three-ways": part1.effects(path=True),
        "4-the-same-card-twice": part1.twice(step=4),
        "6-two-changes-clash": D.renumber(clash, 6),
        "7-three-clocks": part1b.counter_tie(step=7),
        "8-a-rule-is-a-choice": part1b.three_rules(path=True),
        "9-a-delete-leaves-a-mark": D.renumber(late, 9),
    }
    return {FOLDER + NAME + k + ".svg": v for k, v in pics.items()}
