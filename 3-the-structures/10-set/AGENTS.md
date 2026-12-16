# AGENTS.md: Chapter 10, Set

Read the root [AGENTS.md](../../AGENTS.md) and the Part 3 [AGENTS.md](../AGENTS.md) first.

## The thing, the people, their edits

- The thing: one shopping list ("bread").
- The people: Ana, Ben, Cara.
- First edits: Ana adds milk, Ben adds eggs.
- Opening guess: "What should all three phones show?"
- Operations: "+ milk Ana#1", "delete milk Ben#2 (names Ana#1)". Every card has its own id (the writer's name and next number), also a delete card. A delete card also names the ids it removes. Ben#2 is Ben's delete of milk.
- The clash: Ana, offline at home, plans a cake and adds milk again (Ana#2, 6:00). Ben, offline in the shop, buys the milk he saw and deletes it (names Ana#1, 7:00). Cara adds jam (Cara#1, 8:00).
- Cara's question (page 05, frame 5): one milk row or two? Told with the real cards only: Ana#2 and Ben's delete Ben#2 reach Cara, under add wins. Cara makes no milk card. Her only card on the clash day is Cara#1, jam. Two people adding the same thing is edge case 1 of page 13 (rice).
- Ids mean one card on every page. Ana#1 is always Ana's first milk. Later cards go on counting, delete cards too: Ana#3 and Ben#3 add Dan and Ana#4 deletes Dan; Cara#2 (added the day before the butter scene, after the clash day) and Ben#4 add butter and Ana#5 deletes butter (page 08); Ana#6 is tea on the plane, days after page 08 (page 09); Ana#7 is tea after the cleanup (page 13); Ben#5 and Cara#3 are rice, Ben#6 deletes rice, Ben#7 is Ben's rice again, Ben#8 deletes tea (page 13).
- Every writer counts 1, 2, 3 with no gaps, and a higher number is always a later card. Never make a card in a "what if" and then take it back.
- Remove wins: a delete removes the adds it names and every add of the same item made without knowing about it. Each add card carries a "has seen" list (its writer's version vector: the last id seen from each writer, its own card included; writers with no card yet are left out). If the add's has-seen list includes the delete, the add stays; else the delete wins. Ana#2 has seen Ana#2, Ben#1; Cara#1 jam has seen Ana#1, Ben#1, Cara#1; Ben#7 rice has seen Ana#6, Ben#7, Cara#3 (page 13, edge case 2).
- Way 1b on the clash (page 07): a plain merge brings Ben's deleted milk back. It keeps deletes only with grey rows in the lists: per item = 2P-Set (home of the word: page 07), per card id = OR-Set state.
- Edge case 3 (page 13): Cara has no signal; Ana#7 tea reaches Ben; Ben's delete Ben#8 reaches Ana; Ana loses her signal; Ben's outbox sends both to Cara, order not fixed, the delete arrives first.
- A late copy of a card comes only from an outbox that has not heard "got it" from every phone (no signal), never from a card that is "stuck".
- Page 04 teaches the outbox and "got it" rule, so the chapter stands alone. Page 10 goes back to page 04, test 2 (Ana has no signal, Ana#1 still in her outbox), and Ben deletes milk before test 3. His delete reaches Cara and waits in his outbox for Ana.
- Say "delete" for the action everywhere, also for Dan. "Remove wins" is only the name of the rule.

## Badges allowed here

- The clash rules of this structure: add wins; remove wins; last writer wins, per item.
- The ways every structure chapter shows: newest whole list wins, a lock, a server sets the order, operations.
- "Seen it? Skip" on the repeated pages 03, 04, 09 (and 10 when it has nothing new).

## What NOT to include

- No other structure: no flag, no register, no counter, no map, no text, no tree, no graph. Every example, app and edge case is on one shopping list ("bread").

## New work the plan names for this chapter

- Cara's question (one milk or two); remove wins redrawn as a members list; every rule as Part 2-style frames; the market table.

## Known faults to avoid

- The setup icon is three people around one thing (`three-people`), never a crossed-out cloud.
- A clash, a tie-break and a hidden row each have their own icon: `clash`, `lowest-id-wins`, `tombstone`.
- Say "delete card" (an envelope) everywhere. Never "delete note".
- Official terms: plain word first, then the official term next to it in the main text at its home page, then use either (root AGENTS.md, "The words we use"). "Grey row (a tombstone)" is named where the grey row is first drawn, never in small print only.
- Add Cara where her own clashing change adds value.
- Number the ways as in the option tree of chapter 02, everywhere: 1 send the whole list, with 1a newest whole list wins and 1b merge the whole lists (a state-based CRDT); 2a a lock; 2b a server sets the order; 3 operations (an operation-based CRDT), then a clash rule.

## Plan for pages not written yet

The public pages below say only "This page is coming." Their plan lives here. When you write a page, take its plan out of this file.

All 13 pages of this chapter are written. Pictures of pages 09 to 13 are drawn in `tools/scenes/set10b.py`.
