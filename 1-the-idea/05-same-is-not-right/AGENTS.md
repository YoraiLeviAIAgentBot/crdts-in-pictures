# AGENTS.md: Chapter 05, Same is not right

Read the root [AGENTS.md](../../AGENTS.md) and this part's [AGENTS.md](../AGENTS.md) first.

## The thing, the people, their edits

- The shopping list (bread, milk, eggs), with Ana, Ben and Cara.

## Badges allowed here

- same-is-not-right, deltas--add-wins, deltas--remove-wins, deltas--last-writer-wins

## What NOT to include

- No other structure than the shopping list.


## Known faults to avoid

- The setup icon is three people around one thing (`three-people`), never a crossed-out cloud.
- A clash, a tie-break and a hidden row each have their own icon: `clash`, `lowest-id-wins`, `tombstone`.
- Say "delete card" (an envelope) everywhere. Never "delete note".
- The word "tombstone" appears only in small print, once, after the reader understands the grey row.
- Add Cara where her own clashing change adds value.
- Number the ways as in the option tree of chapter 02, everywhere: 1 newest whole list wins; 2a a lock; 2b a server sets the order; 3 deltas, then a tie rule.

## Pages

All pages of this chapter are written. The scenes are drawn by `tools/scenes/part1b.py`. To redraw them, run `python3 tools/make_scenes.py`, then `python3 tools/build.py`.

Story facts: the same clash as chapter 10 page 05: "+ milk Ana#2" 6:00, "delete milk Ben#2 (names Ana#1)" 7:00, "+ jam Cara#1" 8:00. Page 01 settles it with last writer wins (milk gone). Page 03: add wins keeps milk; remove wins and last writer wins lose it.
