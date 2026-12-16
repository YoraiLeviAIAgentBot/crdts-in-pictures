# AGENTS.md: Chapter 14, Map

Read the root [AGENTS.md](../../AGENTS.md) and the Part 3 [AGENTS.md](../AGENTS.md) first.

## The thing, the people, their edits

- The thing: one contact card: name, phone, mail, address.
- The people: Ana, Ben and Cara.
- First edits: Ana changes the phone, Ben changes the mail. Then both change the address.
- Opening guess: "Whose card is right?"
- Operations: "phone = 052..., Ana#1", "delete box 'fax', Ben#2".
- The clash: both change the address.
- Cara's clash: Cara deletes the address box while Ana edits it.

## Badges allowed here

- The clash rules of this structure: last writer wins per box; whole card newest wins; keep both per box; a delete resets the box (an edit after a delete starts an empty box).
- The ways every structure chapter shows: newest whole list wins, a lock, a server sets the order, operations.
- "Seen it? Skip" on the repeated pages 03, 04, 09 (and 10 when it has nothing new).

## What NOT to include

- No other structure: no set, no flag, no register, no counter, no text, no tree, no graph. Every example, app and edge case is on one contact card: name, phone, mail, address.

## New work the plan names for this chapter

- Amounts example moved here from the set story; task-board scene; the market table.

## Known faults to avoid

- The setup icon is three people around one thing (`three-people`), never a crossed-out cloud.
- A clash, a tie-break and a hidden row each have their own icon: `clash`, `lowest-id-wins`, `tombstone`.
- Say "delete card" (an envelope) everywhere. Never "delete note".
- Official terms: plain word first, then the official term next to it in the main text at its home page, then use either (root AGENTS.md, "The words we use"). "Grey row (a tombstone)" is named where the grey row is first drawn, never in small print only.
- Add Cara where her own clashing change adds value.
- Number the ways as in the option tree of chapter 02, everywhere: 1 send the whole list, with 1a newest whole list wins and 1b merge the whole lists (a state-based CRDT); 2a a lock; 2b a server sets the order; 3 operations (an operation-based CRDT), then a clash rule.

## Plan for pages not written yet

The public pages below say only "This page is coming." Their plan lives here. When you write a page, take its plan out of this file.

### 01-the-setup.md

What this page must show:

- [ ] Part card "Part 1: the setup" (icon: three people around one contact card: name, phone, mail, address).
- [ ] Frames: 1 one contact card: name, phone, mail, address on three phones, all connected
- [ ] 2 phones go offline
- [ ] 3 each makes an edit (Ana changes the phone, Ben changes the mail.
- [ ] Then both change the address)
- [ ] 4 the guess: ""Whose card is right?"".

### 02-all-the-options.md

What this page must show:

- [ ] The option tree for this structure: whole value wins / ask the server (lock, server sets the order) / operations, then last writer wins per box; whole card newest wins; keep both per box; a delete resets the box (an edit after a delete starts an empty box).
- [ ] EVERY option shown: icon + one plain line + a tiny picture of its effect on one contact card: name, phone, mail, address.

### 03-the-first-ideas.md

This page repeats a page of every structure chapter. When it is written, it gets the "Seen it? Skip" badge,
a one-line summary for this structure, and a jump link to the next page you must read. If it has a twist for
this structure, it loses the badge and gets a "New here" line instead.

What this page must show:

- [ ] Walk 1: the newest whole value wins, frames 1-4, on one contact card: name, phone, mail, address: what is lost.
- [ ] Walk 2: the lock, frames 1-3 ("may I edit?" bubble, grey button, spinner).

### 04-deltas-and-arrival.md

This page repeats a page of every structure chapter. When it is written, it gets the "Seen it? Skip" badge,
a one-line summary for this structure, and a jump link to the next page you must read. If it has a twist for
this structure, it loses the badge and gets a "New here" line instead.

What this page must show:

- [ ] Part card "operations".
- [ ] Frames: every action on one contact card: name, phone, mail, address is an operation ("phone = 052..., Ana#1", "delete box 'fax', Ben#2"); each card has an id; apply all cards.
- [ ] Part card "arrival".
- [ ] Three tests on one contact card: name, phone, mail, address: other order, through Cara, twice.

### 05-the-clash.md

What this page must show:

- [ ] Frames: the clash on one contact card: name, phone, mail, address: both change the address, each card drawn with its id and time.
- [ ] Cara's own clashing change where it adds value (Cara deletes the address box while Ana edits it).
- [ ] If a delete is involved: the trash can shows exactly what the deleter SAW, and one line "we come back to deletes on page 09".

### 06-each-rule.md

What this page must show:

- [ ] One section per clash rule (last writer wins per box; whole card newest wins; keep both per box; a delete resets the box (an edit after a delete starts an empty box)).
- [ ] Each walk like Part 2 of the shopping list: frame 1 who has what; frame 2 the cards travel (with clocks); frame 3 what each phone does and why, told in words; frame 4 the end state on all phones.
- [ ] Badge on every frame ("Operations > [rule]").
- [ ] Rule line "If ..., then ...".

### 07-side-by-side.md

What this page must show:

- [ ] per box vs whole card, the SAME contact card twice side by side (per box: phone and mail both survive, green; whole card: Ben saved last, Ana's phone edit is lost, red), each on the same edits, differing rows highlighted, so the reader never compares in their head.
- [ ] Then the recap tile: every option and its ending on one contact card: name, phone, mail, address.

### 08-when-to-use-each.md

What this page must show:

- [ ] One small walked scene per rule: per box = a contact card; whole card = a record that must stay in one piece (an address: street and city together); keep both = a price on an order, all on one contact card: name, phone, mail, address.

### 09-a-server-sets-the-order.md

This page repeats a page of every structure chapter. When it is written, it gets the "Seen it? Skip" badge,
a one-line summary for this structure, and a jump link to the next page you must read. If it has a twist for
this structure, it loses the badge and gets a "New here" line instead.

What this page must show:

- [ ] Part card.
- [ ] Frames: both cards go to the server; it numbers them (or refuses one: per box, the later number wins); every phone follows.
- [ ] What it costs: a connection to settle.

### 10-deletes.md

This page repeats a page of every structure chapter. When it is written, it gets the "Seen it? Skip" badge,
a one-line summary for this structure, and a jump link to the next page you must read. If it has a twist for
this structure, it loses the badge and gets a "New here" line instead.

What this page must show:

- [ ] the chapter 07 shape on one contact card: name, phone, mail, address: envelope vs grey row, late card, with and without side by side, pile-up, cleanup.

### 11-in-real-apps.md

What this page must show:

- [ ] Part card "the same problem in apps you know" with the rule badges it will show.
- [ ] One scene per app: the app's screen drawn as a sketch (no logos), you and a colleague, each sees their own move, then what both see after.
- [ ] Each scene opens with a told mapping line ("In this app, [mapping].
- [ ] Ana and Ben are two people using it offline.") and carries the rule badge the app chose.
- [ ] Apps: a task card in a task board (status, assignee, title; Linear: the server orders each field, second-hand source); a budget app's fields (Actual Budget: last writer wins per field, with a hybrid clock).

### 12-the-market.md

What this page must show:

- [ ] A table: product or library / what the user sees / shape and rule it uses / is it a CRDT? / source (link in place) / how sure (read the vendor's page, or second-hand).
- [ ] Rows: Ditto (map: add wins, scalars inside are registers); Liveblocks (object merged per property); Actual Budget; Azure Cosmos DB (whole item last writer wins, or your own merge code); Riak (map with reset on delete); Redis Active-Active (hash: add wins).
- [ ] Then "Alternatives": the non-CRDT ways these products use.

### 13-edge-cases-and-recap.md

What this page must show:

- [ ] One small walked picture per edge case (a map whose boxes are counters (shopping list with amounts: milk 1, eggs 6); a map inside a map; move a box and edit it at once (street and city must change together)).
- [ ] Then the say-it-back card for this structure, and a "test yourself" list of 3 questions with the answers folded.
- [ ] Footer: next chapter.

### README.md

What the chapter page must show:

- [ ] The structure icon, its name, one plain line ("named boxes, each holding its own value"), where you meet it (a contact card, a task card, a settings page), one preview picture (the clash), and the list of pages.

Preview picture (the clash): not drawn yet.
