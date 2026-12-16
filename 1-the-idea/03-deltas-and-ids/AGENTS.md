# AGENTS.md: Chapter 03, Deltas and ids: send only the change

Read the root [AGENTS.md](../../AGENTS.md) and this part's [AGENTS.md](../AGENTS.md) first.

## The thing, the people, their edits

- The shopping list (bread, milk, eggs), with Ana, Ben and Cara.

## Badges allowed here

- delta-card, same-on-all

## What NOT to include

- No other structure than the shopping list.

## New work the plan names for this chapter

- The id picture (who + number) on its own.

## Known faults to avoid

- The setup icon is three people around one thing (`three-people`), never a crossed-out cloud.
- A clash, a tie-break and a hidden row each have their own icon: `clash`, `lowest-id-wins`, `tombstone`.
- Say "delete card" (an envelope) everywhere. Never "delete note".
- The word "tombstone" appears only in small print, once, after the reader understands the grey row.
- Add Cara where her own clashing change adds value.
- Number the ways as in the option tree of chapter 02, everywhere: 1 newest whole list wins; 2a a lock; 2b a server sets the order; 3 deltas, then a tie rule.

## Plan for pages not written yet

The public pages below say only "This page is coming." Their plan lives here. When you write a page, take its plan out of this file.

### 01-every-action-is-a-delta.md

What this page must show:

- [ ] Picture: three cards: "+ milk Ana#1", "delete milk Ana#1", "rename".
- [ ] Learns: a delta is only the change.
- [ ] Every action makes one.

### 02-the-id.md

What this page must show:

- [ ] Picture: one card, with arrows to "who: Ana" and "number: 1".
- [ ] Learns: an id is who made it and its number.

### 03-apply-every-card.md

What this page must show:

- [ ] Frames 1-3: 1 Ana sends +milk, Ben sends +eggs
- [ ] 2 each phone applies both
- [ ] 3 both show bread, milk, eggs.
- [ ] Rule: If a phone holds the same cards as another, then it shows the same list.

### 04-three-tests.md

What this page must show:

- [ ] 03.4 Test 1: another order
  - [ ] Side by side: Ana's phone gets milk then eggs; Ben's gets eggs then milk; same list.
- [ ] 03.5 Test 2: through Cara
  - [ ] Frames: Ana's card goes to Cara, Cara passes it to Ben.
  - [ ] Same list.
- [ ] 03.6 Test 3: the same card twice
  - [ ] Frames: "+milk Ana#1" arrives, then again; the phone sees Ana#1 is already held and ignores it.
  - [ ] Still one milk.

### 05-the-promise-has-a-name.md

What this page must show:

- [ ] Picture: three phones, same cards, same list, with the word "convergence".
- [ ] Then the word CRDT: "a way to store data so phones can combine changes by themselves".
- [ ] The maths names in small print only.

### README.md

Preview picture: not drawn yet.
