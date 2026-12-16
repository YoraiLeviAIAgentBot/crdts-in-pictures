# AGENTS.md: Chapter 08, Where CRDTs are used, and where teams choose not to

Read the root [AGENTS.md](../../AGENTS.md) and this part's [AGENTS.md](../AGENTS.md) first.

## The thing, the people, their edits

- The shopping list (bread, milk, eggs), with Ana, Ben and Cara.

## Badges allowed here

- none special

## What NOT to include

- No other structure than the shopping list.

## New work the plan names for this chapter

- The three-tile picture.

## Known faults to avoid

- The setup icon is three people around one thing (`three-people`), never a crossed-out cloud.
- A clash, a tie-break and a hidden row each have their own icon: `clash`, `lowest-id-wins`, `tombstone`.
- Say "delete card" (an envelope) everywhere. Never "delete note".
- Official terms: plain word first, then the official term next to it in the main text at its home page, then use either (root AGENTS.md, "The words we use"). "Grey row (a tombstone)" is named where the grey row is first drawn, never in small print only.
- Add Cara where her own clashing change adds value.
- Number the ways as in the option tree of chapter 02, everywhere: 1 send the whole list, with 1a newest whole list wins and 1b merge the whole lists (a state-based CRDT); 2a a lock; 2b a server sets the order; 3 operations (an operation-based CRDT), then a clash rule.

## Plan for pages not written yet

The public pages below say only "This page is coming." Their plan lives here. When you write a page, take its plan out of this file.

### 01-three-approaches.md

What this page must show:

- [ ] Picture: three tiles: a text CRDT where people type together; last writer wins per field with a simple relay server; a server decides, no CRDT.
- [ ] Each tile names 2-3 products, with links in place.

### 02-why-some-say-no.md

What this page must show:

- [ ] Two quotes linked in place: a design tool that calls its own scheme "not a true CRDT"; a canvas tool that says general CRDTs do not fit canvas data.

### 03-when-you-need-none.md

What this page must show:

- [ ] Picture: one writer at a time, or always online: a lock or a server is enough.

### README.md

Preview picture: not drawn yet.
