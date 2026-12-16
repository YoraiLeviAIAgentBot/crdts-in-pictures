# AGENTS.md: Chapter 03, Operations and ids: send only the change

Read the root [AGENTS.md](../../AGENTS.md) and this part's [AGENTS.md](../AGENTS.md) first.

## The thing, the people, their edits

- The shopping list (bread, milk, eggs), with Ana, Ben and Cara.

## Badges allowed here

- deltas (the badge "Operations"), same-on-all

## What NOT to include

- No other structure than the shopping list.

## Known faults to avoid

- The setup icon is three people around one thing (`three-people`), never a crossed-out cloud.
- A clash, a tie-break and a hidden row each have their own icon: `clash`, `lowest-id-wins`, `tombstone`.
- Say "delete card" (an envelope) everywhere. Never "delete note".
- Official terms: plain word first, then the official term next to it in the main text at its home page, then use either (root AGENTS.md, "The words we use"). "Grey row (a tombstone)" is named where the grey row is first drawn, never in small print only.
- Add Cara where her own clashing change adds value.
- Number the ways as in the option tree of chapter 02, everywhere: 1 send the whole list, with 1a newest whole list wins and 1b merge the whole lists (a state-based CRDT); 2a a lock; 2b a server sets the order; 3 operations (an operation-based CRDT), then a clash rule.

## Pages

All pages of this chapter are written. The scenes are drawn by `tools/scenes/part1.py`. To redraw them, run `python3 tools/scenes/part1.py`, then `python3 tools/build.py`.

Story facts used across Part 1, chapters 01 to 03: Ana adds milk on a plane, Ben adds eggs in a tunnel, Cara stays at home with a signal and makes no edit in chapter 01.
Whole-list times: Cara 5:00, Ana 6:00, Ben 7:00. Ids: Ana#1 milk, Ben#1 eggs, Ben#2 Ben's delete of milk (page 01 example, then chapter 04). Every card has its own id, also a delete card ("delete milk Ben#2 (names Ana#1)"). Test 2 of page 04 uses only "signal" and "no signal": Ben has no signal in step 1, Ana has none in step 2. Cara adds jam on the lock page and on the operation page; on the operation page it is "+ jam Cara#1", the same card as in chapter 05 and chapter 10. Ben#1 (eggs) is shown before Ben#2 (his delete of milk).
