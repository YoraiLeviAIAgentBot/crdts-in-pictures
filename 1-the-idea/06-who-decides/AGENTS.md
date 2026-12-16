# AGENTS.md: Chapter 06, Who decides

Read the root [AGENTS.md](../../AGENTS.md) and this part's [AGENTS.md](../AGENTS.md) first.

## The thing, the people, their edits

- The shopping list (bread, milk, eggs), with Ana, Ben and Cara.

## Badges allowed here

- app-decides, server-rejects, person-decides, keep-both, lock

## What NOT to include

- No other structure than the shopping list.

## New work the plan names for this chapter

- All seven answers walked on the milk clash; AI and vote pictures.

## Known faults to avoid

- The setup icon is three people around one thing (`three-people`), never a crossed-out cloud.
- A clash, a tie-break and a hidden row each have their own icon: `clash`, `lowest-id-wins`, `tombstone`.
- Say "delete card" (an envelope) everywhere. Never "delete note".
- Official terms: plain word first, then the official term next to it in the main text at its home page, then use either (root AGENTS.md, "The words we use"). "Grey row (a tombstone)" is named where the grey row is first drawn, never in small print only.
- Add Cara where her own clashing change adds value.
- Number the ways as in the option tree of chapter 02, everywhere: 1 send the whole list, with 1a newest whole list wins and 1b merge the whole lists (a state-based CRDT); 2a a lock; 2b a server sets the order; 3 operations (an operation-based CRDT), then a clash rule.

## Plan for pages not written yet

The public pages below say only "This page is coming." Their plan lives here. When you write a page, take its plan out of this file.

### 01-seven-answers.md

What this page must show:

- [ ] Picture: seven tiles: code, at merge; code, at read time; a server; a person; an AI; nobody (the clash stays visible); before the write (agree first).

### 02-code-at-merge.md

What this page must show:

- [ ] Frames: both cards arrive; the clash rule decides at once; nobody sees a clash.

### 03-code-when-you-look.md

What this page must show:

- [ ] Frames: the phone keeps both cards; a small rule picks which one to show.

### 04-a-server.md

What this page must show:

- [ ] Frames: both cards go to the server; it keeps the first and refuses the second; Ben's phone shows his edit jump back.

### 05-a-person.md

What this page must show:

- [ ] Frames: milk shows a clash mark: "Ben removed this, Ana added it again"; buttons "keep" and "remove"; Ana taps "keep"; all phones follow.

### 06-an-ai.md

What this page must show:

- [ ] One picture: a model reads both and writes a choice.
- [ ] Text: only research so far; in merge-conflict studies the best models match people a bit over half the time (links in place, marked "search only").

### 07-nobody.md

What this page must show:

- [ ] Frames: both versions stay as "siblings" until someone acts (a real database does this, linked).

### 08-agree-first.md

What this page must show:

- [ ] Two small walks: the lock (from 02.3); a vote (3 of 5 servers must say yes).
- [ ] Rule: If most servers agree first, then there is no clash, but you need most servers up.

### README.md

Preview picture: not drawn yet.
