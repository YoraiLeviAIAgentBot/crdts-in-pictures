# AGENTS.md: Chapter 13, Counter

Read the root [AGENTS.md](../../AGENTS.md) and the Part 3 [AGENTS.md](../AGENTS.md) first.

## The thing, the people, their edits

- The thing: jars of jam at a market stall (10 jars).
- The people: Ana, Ben and Cara.
- First edits: Ana sells 2, Ben sells 3, both offline.
- Opening guess: "How many jars are left?"
- Deltas: "-2 Ana#1", "-3 Ben#1".
- The clash: whole numbers: 8 vs 7 (both wrong).
- Cara's clash: Cara restocks: "set to 20".

## Badges allowed here

- The tie rules of this structure: adds up (value = start + all cards: 5); bounded (never below zero: each phone holds a share of the jars it may sell); set beats add, or add beats set (Cara's "set to 20" vs the sales: the team must choose).
- The ways every structure chapter shows: newest whole copy wins, a lock, a server sets the order, deltas.
- "Seen it? Skip" on the repeated pages 03, 04, 09 (and 10 when it has nothing new).

## What NOT to include

- No other structure: no set, no flag, no register, no map, no text, no tree, no graph. Every example, app and edge case is on jars of jam at a market stall (10 jars).

## New work the plan names for this chapter

- Bounded counter walk; set vs add walk; the market table.

## Known faults to avoid

- The setup icon is three people around one thing (`three-people`), never a crossed-out cloud.
- A clash, a tie-break and a hidden row each have their own icon: `clash`, `lowest-id-wins`, `tombstone`.
- Say "delete card" (an envelope) everywhere. Never "delete note".
- The word "tombstone" appears only in small print, once, after the reader understands the grey row.
- Add Cara where her own clashing change adds value.
- Number the ways as in the option tree of chapter 02, everywhere: 1 newest whole copy wins; 2a a lock; 2b a server sets the order; 3 deltas, then a tie rule.
