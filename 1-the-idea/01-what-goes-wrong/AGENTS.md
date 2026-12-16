# AGENTS.md: Chapter 01, What goes wrong without CRDTs

Read the root [AGENTS.md](../../AGENTS.md) and this part's [AGENTS.md](../AGENTS.md) first.

## The thing, the people, their edits

- The shopping list (bread, milk, eggs), with Ana, Ben and Cara.

## Badges allowed here

- three-people

## What NOT to include

- No other structure than the shopping list.

## New work the plan names for this chapter

- Recap page.

## Known faults to avoid

- The setup icon is three people around one thing (`three-people`), never a crossed-out cloud.
- A clash, a tie-break and a hidden row each have their own icon: `clash`, `lowest-id-wins`, `tombstone`.
- Say "delete card" (an envelope) everywhere. Never "delete note".
- The word "tombstone" appears only in small print, once, after the reader understands the grey row.
- Add Cara where her own clashing change adds value.
- Number the ways as in the option tree of chapter 02, everywhere: 1 newest whole list wins; 2a a lock; 2b a server sets the order; 3 deltas, then a tie rule.

## Plan for pages not written yet

The public pages below say only "This page is coming." Their plan lives here. When you write a page, take its plan out of this file.

### 01-one-list-three-phones.md

What this page must show:

- [ ] Picture: three phones, each with "shopping list: bread", all connected.
- [ ] Learns: each phone keeps its own copy.

### 02-offline-is-normal.md

What this page must show:

- [ ] Picture: Ana on a plane, Ben in a tunnel, the phones still edit; an outbox on each phone holds the changes.
- [ ] Learns: you can edit without a signal; changes wait.

### 03-two-edits-two-lists.md

What this page must show:

- [ ] Picture: Ana adds milk, Ben adds eggs.
- [ ] The phones now differ, marked "different lists".

### 04-the-question.md

What this page must show:

- [ ] Picture: both phones with "?" in the list.
- [ ] Beside it the three demands: the same list everywhere; nothing lost by accident; nobody in charge.
- [ ] Learns: the goal, in plain words.

### 05-recap.md

What this page must show:

- [ ] One line per section, and the guess: "What would you do?"

### README.md

Preview picture: not drawn yet.
