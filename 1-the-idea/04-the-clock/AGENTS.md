# AGENTS.md: Chapter 04, The clock

Read the root [AGENTS.md](../../AGENTS.md) and this part's [AGENTS.md](../AGENTS.md) first.

## The thing, the people, their edits

- The shopping list (bread, milk, eggs), with Ana, Ben and Cara.

## Badges allowed here

- the-clash (page 01), deltas--last-writer-wins (pages 02 to 04), tie-break (page 05)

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

All pages of this chapter are written. The scenes are drawn by `tools/scenes/part1b.py`. To redraw them, run `python3 tools/make_scenes.py`, then `python3 tools/build.py`.

Story facts: the list starts as in chapter 03 (bread, milk, eggs; cards Ana#1 milk, Ben#1 eggs). Every card has its own id (writer's name and next number). Ana adds milk again (Ana#2, she needs more for a cake); Ben buys the milk and deletes it ("delete milk Ben#2 (names Ana#1)": Ben#2 is his second card). Cara makes no change.
Page 01: no times; Ben's phone is back online first, so Cara gets the delete first; Ana's phone ends with no milk, Ben's and Cara's with milk.
Page 02: Ana 6:00, Ben 7:00; milk goes on every phone. Page 03: Ben deletes at 6:30 with a clock one hour fast (card 7:30), Ana adds at 7:00; milk goes, wrongly.
Page 04: counter clock, six frames; Ana#1 and Ben#1 have count 1, Ben's delete count 2; case 1 (frames 3-5) all online, Ana saw the delete, her card count 3, milk back on every phone; case 2 (frame 6) Ana offline, her card count 2, a tie. The mix clock (hybrid logical clock) gets one main-text sentence.
Page 05: walks the case 2 tie of page 04 (count 2 = count 2); before Ana is back, Cara shows no milk; the tie-break compares the cards' own ids (names first, then numbers): Ana#2 before Ben#2, so milk is on every phone. Say "writer", never "sender".
