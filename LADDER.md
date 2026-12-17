# The ladder: a draft of option B

[⬅️ Previous: The book](README.md) | [📖 Contents](README.md) | [Next ➡️ Part 0: Start here](0-start-here/README.md)

Status: draft for review. It is not part of the book yet.

This page shows how the book would read if it were organized as a ladder. Each rung is one problem. A rung teaches the official words that the problem brings. It reuses pages that exist today. No page moves and none is deleted.
The front door is [the 15-minute path](0-start-here/05-the-15-minute-path.md): 15.9 minutes, measured.

We count at the speed of speech: 150 words a minute, plus 10 seconds for each picture. The numbers below come from the book's own counting script, run on the pages. "Measured" means counted on written pages. A rung with no page counts 0 and is marked.
Budget for the core: 207 minutes (3.5 hours).

## The rungs

### Rung 0. How to read

- Problem: The reader needs to know how to read the book and who is who.
- Official words: a list of the words the book teaches
- Pages, in reading order:
  - [01 How to read this book](0-start-here/01-how-to-read.md): 5.1 min
  - [02 Meet Ana, Ben and Cara](0-start-here/02-meet-ana-ben-and-cara.md): 2.5 min
  - [03 The picture key: what each icon and badge means](0-start-here/03-the-picture-key.md): 6.3 min
  - [04 The words: plain word and official term](0-start-here/04-the-words.md): 5.7 min
- Measured: **19.7 min**
- Note: Budget in the plan: 5 min. The four pages measure far more; the picture key (03) and the word list (04) are the long ones.

### Rung 1. Copies drift apart

- Problem: Two phones edit the same list offline, and the lists differ.
- Official words: replica, optimistic replication, convergence (as the goal)
- Pages, in reading order:
  - [01.01 One list, three phones](1-the-idea/01-what-goes-wrong/01-one-list-three-phones.md): 1.6 min
  - [01.02 Offline is normal](1-the-idea/01-what-goes-wrong/02-offline-is-normal.md): 2.6 min
  - [01.03 Two edits, two lists](1-the-idea/01-what-goes-wrong/03-two-edits-two-lists.md): 2.5 min
  - [01.04 The question, and three demands](1-the-idea/01-what-goes-wrong/04-the-question.md): 2.4 min
  - [01.05 Recap](1-the-idea/01-what-goes-wrong/05-recap.md): 0.9 min
- Measured: **9.9 min**

### Rung 2. Simple fixes, and what they cost

- Problem: Send the whole list, lock it, or let a server set the order. Each has a price.
- Official words: last-writer-wins on the whole document, lock, server order
- Pages, in reading order:
  - [02.01 The option tree](1-the-idea/02-three-ways-to-share/01-the-option-tree.md): 4.8 min
  - [02.02 Way 1: send the whole list](1-the-idea/02-three-ways-to-share/02-newest-list-wins.md): 10.5 min
  - [02.03 What a server is](1-the-idea/02-three-ways-to-share/03-what-a-server-is.md): 2.0 min
  - [02.04 Way 2a: a lock](1-the-idea/02-three-ways-to-share/04-a-lock.md): 6.5 min
  - [02.05 Way 2b: a server sets the order](1-the-idea/02-three-ways-to-share/05-a-server-sets-the-order.md): 4.5 min
  - [02.06 Why offline wins](1-the-idea/02-three-ways-to-share/06-why-offline-wins.md): 3.0 min
- Measured: **31.4 min**
- Note: Page 02.02 (way 1: send the whole list) also shows merging whole lists. That is the part of rung 4 that exists today.

### Rung 3. Send only the change

- Problem: One card per action. Cards must arrive in any order and twice.
- Official words: operation, operation-based CRDT, unique id (dot), replica id, ack, idempotent, commutative
- Pages, in reading order:
  - [03.01 Every action is an operation](1-the-idea/03-deltas-and-ids/01-every-action-is-a-delta.md): 2.6 min
  - [03.02 The id on every card](1-the-idea/03-deltas-and-ids/02-the-id.md): 3.7 min
  - [03.03 Apply every card](1-the-idea/03-deltas-and-ids/03-apply-every-card.md): 4.9 min
  - [03.04 Three tests: another order, through Cara, the same card twice](1-the-idea/03-deltas-and-ids/04-three-tests.md): 6.9 min
  - [03.05 The promise has a name](1-the-idea/03-deltas-and-ids/05-the-promise-has-a-name.md): 2.9 min
- Measured: **20.9 min**

### Rung 4. Send the whole state, and merge

- Problem: Send the whole state and merge it, or send only the changed part.
- Official words: state-based CRDT, merge (join), associative, delta-state CRDT
- Pages, in reading order:
  - [03b.00 Send the whole list, and merge, in about 8 minutes](1-the-idea/03b-send-the-whole-state/00-core.md): 8.8 min
- Measured: **8.8 min**
- Note: One core page, written. It tells way 1b step by step on Ana, Ben and Cara, shows the three merge laws on the same lists, names the weak point (a deleted item comes back; tombstones, 2P-Set, OR-Set state) and the cost (the whole state travels; delta-state CRDT). It reuses two pictures of page 02.02. Page 02.02 stays in rung 2.

### Rung 5. Which change came first?

- Problem: Two changes happen with no order between them. The phones need a rule that does not trust wall clocks.
- Official words: happened-before, concurrent, Lamport clock, version vector, hybrid clock, tie-break
- Pages, in reading order:
  - [04.01 A broken version: last to arrive wins](1-the-idea/04-the-clock/01-last-to-arrive.md): 7.5 min
  - [04.02 A time stamp on each card](1-the-idea/04-the-clock/02-time-stamps.md): 6.5 min
  - [04.03 When phone clocks are wrong](1-the-idea/04-the-clock/03-wrong-clocks.md): 6.0 min
  - [04.04 Other clocks](1-the-idea/04-the-clock/04-other-clocks.md): 11.5 min
  - [04.05 A tie: the same time](1-the-idea/04-the-clock/05-a-tie.md): 6.8 min
- Measured: **38.3 min**
- Note: Version vectors are only named on 04.04. A page of their own is planned.

### Rung 6. Two concurrent changes need a rule

- Problem: Two people change the same item at once. Someone must decide who wins.
- Official words: conflict, LWW register, add-wins (OR-Set), remove-wins, multi-value register, sibling, G-Counter, consensus, quorum, intention
- Pages, in reading order:
  - [05.01 All phones agree on a wrong list](1-the-idea/05-same-is-not-right/01-agree-but-wrong.md): 6.2 min
  - [05.02 What each person meant](1-the-idea/05-same-is-not-right/02-what-each-meant.md): 3.1 min
  - [05.03 A rule is a choice](1-the-idea/05-same-is-not-right/03-a-rule-is-a-choice.md): 6.3 min
  - [06.00 Two cards clash: who decides?](1-the-idea/06-who-decides/00-core.md): 11.4 min
- Measured: **27.0 min**
- Note: Written: chapters 05 and 06. Chapter 06 is one core page that walks the seven answers on the milk clash: the code at merge (last writer wins, add wins, remove wins, merge the values), the code at read time, a server, a person, an AI, nobody, most servers first. The main three are the three clash rules. Claims about real systems (Riak, Git, Dynamo) are marked "not checked". The eight small pages 06.01 to 06.08 stay "coming" and would join the reference layer.

### Rung 7. Deletes come back

- Problem: A late card brings back a deleted item. A delete must leave a mark.
- Official words: tombstone, causal delivery, causal stability, garbage collection
- Pages, in reading order:
  - [07.00 Deletes come back, in about 10 minutes](1-the-idea/07-deletes-leave-a-mark/00-core.md): 10.8 min
- Measured: **10.8 min**
- Note: One core page, written. It reuses four pictures of Set page 10.10. The other pages of chapter 07 are still "coming"; they would join the reference layer. Set page 10.10 (12.2 min) stays in the reference layer.

### Rung 8. The catalogue: the structures

- Problem: Each kind of data (set, counter, register, flag, map, text, tree) needs its own rules.
- Official words: G-Set, 2P-Set, OR-Set, G-Counter, PN-Counter, registers, enable-wins flag, OR-Map, sequence CRDT, interleaving, tree move
- Pages, in reading order:
  - [10.00 Set in about 12 minutes](3-the-structures/10-set/00-core.md): 12.0 min
- Measured: **12.0 min**
- Note: Only 1 of 8 structure chapters is written (Set). The other seven count 0 until they exist. The Set core is one page, 00-core.md. Before it, the four pages 01, 05, 07 and 08 measured 38.6 min; they are now in the reference layer.

### Rung 9. Not a CRDT, and how to choose

- Problem: Some problems need another tool.
- Official words: operational transformation, consensus, three-way merge, event sourcing
- Pages, in reading order:
  - [00 Not a CRDT, and how to choose](5-choosing/00-core.md): 11.7 min
- Measured: **11.7 min**
- Note: One core page, written. It walks four problems on the shopping-list team (a budget that must not go below zero, a shared sentence, a trip-plan file, a log of cards). Each teaches one term, then ends with five questions to choose. Chapter 19 pages 01 to 04 stay "coming" and would join the reference layer. Claims about Google Docs and git are marked "not checked".

### Ref. The reference layer

- Problem: the reader wants every rule walked frame by frame, or the market tables.
- Official words: the same words as above, each walked on its own example.
- Pages: the rest of chapter 10 Set, listed below. Walk-throughs of the other seven structures would join it when written.
  - [10.02 All the options](3-the-structures/10-set/02-all-the-options.md): 6.5 min
  - [10.03 The first ideas](3-the-structures/10-set/03-the-first-ideas.md): 7.9 min
  - [10.04 Operations and arrival](3-the-structures/10-set/04-deltas-and-arrival.md): 11.5 min
  - [10.06 Each rule, walked through](3-the-structures/10-set/06-each-rule.md): 19.1 min
  - [10.09 A server sets the order](3-the-structures/10-set/09-a-server-sets-the-order.md): 7.9 min
  - [10.10 Deletes and hidden rows](3-the-structures/10-set/10-deletes.md): 12.2 min
  - [10.11 In real apps](3-the-structures/10-set/11-in-real-apps.md): 12.5 min
  - [10.12 The market](3-the-structures/10-set/12-the-market.md): 5.3 min
  - [10.13 Edge cases and recap](3-the-structures/10-set/13-edge-cases-and-recap.md): 13.6 min
- Measured: **96.5 min**, optional, read on demand

## Rung 8 cut on one structure: chapter 10 Set

Today a reader walks all 13 pages of the Set chapter. The ladder keeps 4 as must-read and moves the rest to the reference layer.

Must-read (1 page): [10.00 Set in about 12 minutes](3-the-structures/10-set/00-core.md), **12.0 min**. It tells the milk story of pages 01 and 05, the three clash rules of pages 06 and 07, and the choice of page 08. It reuses their pictures.
For comparison, the old must-read cut was the four pages 01, 05, 07 and 08: 38.6 min.

Reference layer (9 pages):
  - [10.02 All the options](3-the-structures/10-set/02-all-the-options.md): 6.5 min
  - [10.03 The first ideas](3-the-structures/10-set/03-the-first-ideas.md): 7.9 min
  - [10.04 Operations and arrival](3-the-structures/10-set/04-deltas-and-arrival.md): 11.5 min
  - [10.06 Each rule, walked through](3-the-structures/10-set/06-each-rule.md): 19.1 min
  - [10.09 A server sets the order](3-the-structures/10-set/09-a-server-sets-the-order.md): 7.9 min
  - [10.10 Deletes and hidden rows](3-the-structures/10-set/10-deletes.md): 12.2 min
  - [10.11 In real apps](3-the-structures/10-set/11-in-real-apps.md): 12.5 min
  - [10.12 The market](3-the-structures/10-set/12-the-market.md): 5.3 min
  - [10.13 Edge cases and recap](3-the-structures/10-set/13-edge-cases-and-recap.md): 13.6 min

**Reference: 96.5 min**, plus the old four must-read pages (38.6 min) = 135.1 min.

All 13 pages today: 135.1 min. The cut keeps 29 percent as must-read.

Finding: the plan budgeted 12 minutes per structure. The four pages measure 38.6, about 3.2 times more. To reach 12 minutes, the four pages must be cut or merged, not only picked. Page 11 (in real apps, 12.5 min) is the app scene of the plan; it is in the reference layer here because the four pages already exceed the budget.

## Totals

| Rung | Measured minutes |
|---|---|
| 0. How to read | 19.7 |
| 1. Copies drift apart | 9.9 |
| 2. Simple fixes, and what they cost | 31.4 |
| 3. Send only the change | 20.9 |
| 4. Send the whole state, and merge | 8.8 |
| 5. Which change came first? | 38.3 |
| 6. Two concurrent changes need a rule | 27.0 |
| 7. Deletes come back | 10.8 |
| 8. The catalogue: the structures | 12.0 |
| 9. Not a CRDT, and how to choose | 11.7 |
| **Core, measured** | **190.5** |
| Budget for the core | 207 |
| Reference layer (Set only) | 135.1 |

The measured core is 190.5 minutes against the 207-minute budget. It is not a complete core: rung 8 has one structure of eight. If the seven missing structures each cost what Set costs (38.6), rung 8 alone would be about 308 minutes. That is a projection, not a measurement.

[⬅️ Previous: The book](README.md) | [📖 Contents](README.md) | [Next ➡️ Part 0: Start here](0-start-here/README.md)
