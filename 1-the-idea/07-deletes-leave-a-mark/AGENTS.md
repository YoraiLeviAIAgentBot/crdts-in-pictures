# AGENTS.md: Chapter 07, Deletes leave a mark

Read the root [AGENTS.md](../../AGENTS.md) and this part's [AGENTS.md](../AGENTS.md) first.

## The thing, the people, their edits

- The shopping list (bread, milk, eggs), with Ana, Ben and Cara.

## Badges allowed here

- delete-card, tombstone, trash

## What NOT to include

- No other structure than the shopping list.

## New work the plan names for this chapter

- Edge box: a phone offline for a month.

## Known faults to avoid

- The setup icon is three people around one thing (`three-people`), never a crossed-out cloud.
- A clash, a tie-break and a hidden row each have their own icon: `clash`, `lowest-id-wins`, `tombstone`.
- Say "delete card" (an envelope) everywhere. Never "delete note".
- Official terms: plain word first, then the official term next to it in the main text at its home page, then use either (root AGENTS.md, "The words we use"). "Grey row (a tombstone)" is named where the grey row is first drawn, never in small print only.
- Add Cara where her own clashing change adds value.
- Number the ways as in the option tree of chapter 02, everywhere: 1 send the whole list, with 1a newest whole list wins and 1b merge the whole lists (a state-based CRDT); 2a a lock; 2b a server sets the order; 3 operations (an operation-based CRDT), then a clash rule.

## Plan for pages not written yet

The public pages below say only "This page is coming." Their plan lives here. When you write a page, take its plan out of this file.

### 01-two-things.md

What this page must show:

- [ ] Picture: an envelope "delete milk Ben#2 (names Ana#1)" that the outbox sends until every phone says got it; a grey row in each phone "milk Ana#1 was deleted" that stays.

### 02-ben-deletes-milk.md

What this page must show:

- [ ] Frame 1: milk leaves Ben's screen; a faint grey row stays: "kept hidden, you don't see it".

### 03-a-late-card.md

What this page must show:

- [ ] Frame 2: "+milk Ana#1" arrives late (it was stuck at Cara).
- [ ] "What does Ben's phone do?"

### 04-with-and-without.md

What this page must show:

- [ ] Frame 3, side by side: WITH the row, the card is ignored, milk stays gone; WITHOUT it, milk comes back.

### 05-pile-up.md

What this page must show:

- [ ] Frame 4: a small bar chart, one row per delete, growing.

### 06-cleanup.md

What this page must show:

- [ ] Frame 5: Ana, Ben and Cara each confirm "saw it"; the rows go to the trash; "0 rows".
- [ ] Rule: If every copy has seen the delete, then the grey row can go.
- [ ] The grey row is named here: "grey row (a tombstone)", in the main text.

### 07-recap.md

What this page must show:

- [ ] Say-it-back card: send what you did; merge the same way in any order; choose on purpose whose wish wins.

### README.md

Preview picture: not drawn yet.
