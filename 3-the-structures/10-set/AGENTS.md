# AGENTS.md: Chapter 10, Set

Read the root [AGENTS.md](../../AGENTS.md) and the Part 3 [AGENTS.md](../AGENTS.md) first.

## The thing, the people, their edits

- The thing: one shopping list ("bread").
- The people: Ana, Ben, Cara.
- First edits: Ana adds milk, Ben adds eggs.
- Opening guess: "What should all three phones show?"
- Deltas: "+ milk Ana#1", "delete milk (names Ana#1)". A delete card names the card it removes and has no id of its own.
- The clash: Ana, offline at home, plans a cake and adds milk again (Ana#2, 6:00). Ben, offline in the shop, buys the milk he saw and deletes it (names Ana#1, 7:00). Cara adds jam (Cara#1, 8:00).
- Cara's clash: Cara also adds milk after her jam (Cara#2, 8:30): one milk or two?
- Ids mean one card on every page. Ana#1 is always Ana's first milk. Later cards go on counting: Ana#3 and Ben#2 are Dan, Cara#3 and Ben#3 are butter (page 08).
- Say "delete" for the action everywhere, also for Dan. "Remove wins" is only the name of the rule.

## Badges allowed here

- The tie rules of this structure: add wins; remove wins; last writer wins, per item.
- The ways every structure chapter shows: newest whole list wins, a lock, a server sets the order, deltas.
- "Seen it? Skip" on the repeated pages 03, 04, 09 (and 10 when it has nothing new).

## What NOT to include

- No other structure: no flag, no register, no counter, no map, no text, no tree, no graph. Every example, app and edge case is on one shopping list ("bread").

## New work the plan names for this chapter

- Cara's own clash (one milk or two); remove wins redrawn as a members list; every rule as Part 2-style frames; the market table.

## Known faults to avoid

- The setup icon is three people around one thing (`three-people`), never a crossed-out cloud.
- A clash, a tie-break and a hidden row each have their own icon: `clash`, `lowest-id-wins`, `tombstone`.
- Say "delete card" (an envelope) everywhere. Never "delete note".
- The word "tombstone" appears only in small print, once, after the reader understands the grey row.
- Add Cara where her own clashing change adds value.
- Number the ways as in the option tree of chapter 02, everywhere: 1 newest whole list wins; 2a a lock; 2b a server sets the order; 3 deltas, then a tie rule.

## Plan for pages not written yet

The public pages below say only "This page is coming." Their plan lives here. When you write a page, take its plan out of this file.

### 09-a-server-sets-the-order.md

This page repeats a page of every structure chapter. When it is written, it gets the "Seen it? Skip" badge,
a one-line summary for this structure, and a jump link to the next page you must read. If it has a twist for
this structure, it loses the badge and gets a "New here" line instead.

What this page must show:

- [ ] Part card.
- [ ] Frames: both cards go to the server; it numbers them (or refuses one: the server numbers the list edits); every phone follows.
- [ ] What it costs: a connection to settle.

### 10-deletes.md

This page repeats a page of every structure chapter. When it is written, it gets the "Seen it? Skip" badge,
a one-line summary for this structure, and a jump link to the next page you must read. If it has a twist for
this structure, it loses the badge and gets a "New here" line instead.

What this page must show:

- [ ] the chapter 07 shape on one shopping list ("bread"): envelope vs grey row, late card, with and without side by side, pile-up, cleanup.

### 11-in-real-apps.md

What this page must show:

- [ ] Part card "the same problem in apps you know" with the rule badges it will show.
- [ ] One scene per app: the app's screen drawn as a sketch (no logos), you and a colleague, each sees their own move, then what both see after.
- [ ] Each scene opens with a told mapping line ("In this app, [mapping].
- [ ] Ana and Ben are two people using it offline.") and carries the rule badge the app chose.
- [ ] Apps: a shared shopping-list app (made-up, marked so); an offline sync database for apps (Ditto) whose plain list is one value, so an item is lost; a chat or activity feed (SoundCloud's Roshi: last writer wins per element).

### 12-the-market.md

What this page must show:

- [ ] A table: product or library / what the user sees / shape and rule it uses / is it a CRDT? / source (link in place) / how sure (read the vendor's page, or second-hand).
- [ ] Rows: Ditto (array = whole value, last writer wins); Redis Active-Active (sets: add wins); Riak (ORSWOT: add-wins set; used at bet365, per a talk title); SoundCloud Roshi (last-writer-wins element set, with cleanup); Akka (grow-only set); Yjs, Automerge (lists, used as sets).
- [ ] Then "Alternatives": the non-CRDT ways these products use.

### 13-edge-cases-and-recap.md

What this page must show:

- [ ] One small walked picture per edge case (two people add the same thing (a set keeps one; a "bag" keeps two, see Part 4); delete then add again by the same person; delete a thing you never saw; Cara offline for a week (grey rows wait); one phone's clock is wrong (last writer wins picks the wrong edit)).
- [ ] Then the say-it-back card for this structure, and a "test yourself" list of 3 questions with the answers folded.
- [ ] Footer: next chapter.
