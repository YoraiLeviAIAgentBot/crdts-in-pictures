# Structure first: a draft of option C

[⬅️ Previous: The book](README.md) | [📖 Contents](README.md) | [Next ➡️ Part 0: Start here](0-start-here/README.md)

Status: draft for review. It is not part of the book yet.

Draft for review: the book ordered by data structure; the current book is unchanged.

This page shows how the book would read as a handbook. The reader does the short core once, then jumps to the one structure they need ("I need a counter"). Each structure chapter stands alone. It reuses pages that exist today. No page moves and none is deleted.

We count at the speed of speech: 150 words a minute, plus 10 seconds for each picture. The numbers come from the book's own counting script, run on the pages. A part with no page counts 0 and is marked "not written".
Budget for the core: 35 minutes.

## The running order

### Part 0. How to read

- Reader's job: learn how to read the book and who is who.
- Pages, in reading order:
  - [01 How to read this book](0-start-here/01-how-to-read.md): 5.1 min
  - [02 Meet Ana, Ben and Cara](0-start-here/02-meet-ana-ben-and-cara.md): 2.5 min
  - [03 The picture key: what each icon and badge means](0-start-here/03-the-picture-key.md): 6.3 min
- Measured: **14.0 min**

### The core: one short read before any structure

- Reader's job: meet the problem, the simplest idea that works, and the words every structure chapter uses.
- Pages, in reading order:
  - [04 The words: plain word and official term](0-start-here/04-the-words.md): 5.8 min
  - [01.01 One list, three phones](1-the-idea/01-what-goes-wrong/01-one-list-three-phones.md): 1.6 min
  - [01.03 Two edits, two lists](1-the-idea/01-what-goes-wrong/03-two-edits-two-lists.md): 2.5 min
  - [01.04 The question, and three demands](1-the-idea/01-what-goes-wrong/04-the-question.md): 2.4 min
  - [02.01 The option tree](1-the-idea/02-three-ways-to-share/01-the-option-tree.md): 4.8 min
  - [03.01 Every action is an operation](1-the-idea/03-deltas-and-ids/01-every-action-is-a-delta.md): 2.6 min
  - [03.02 The id on every card](1-the-idea/03-deltas-and-ids/02-the-id.md): 3.7 min
  - [03.03 Apply every card](1-the-idea/03-deltas-and-ids/03-apply-every-card.md): 4.9 min
  - [03.05 The promise has a name](1-the-idea/03-deltas-and-ids/05-the-promise-has-a-name.md): 2.9 min
- Measured: **31.1 min** (budget 35)
- Left out of the core (still in the book, still in the full path):
  - [01.02 Offline is normal](1-the-idea/01-what-goes-wrong/02-offline-is-normal.md): 2.6 min
  - [01.05 Recap](1-the-idea/01-what-goes-wrong/05-recap.md): 0.9 min
  - [02.02 Way 1: send the whole list](1-the-idea/02-three-ways-to-share/02-newest-list-wins.md): 10.5 min
  - [02.03 What a server is](1-the-idea/02-three-ways-to-share/03-what-a-server-is.md): 2.0 min
  - [02.04 Way 2a: a lock](1-the-idea/02-three-ways-to-share/04-a-lock.md): 6.5 min
  - [02.05 Way 2b: a server sets the order](1-the-idea/02-three-ways-to-share/05-a-server-sets-the-order.md): 4.5 min
  - [02.06 Why offline wins](1-the-idea/02-three-ways-to-share/06-why-offline-wins.md): 3.0 min
  - [03.04 Three tests: another order, through Cara, the same card twice](1-the-idea/03-deltas-and-ids/04-three-tests.md): 6.9 min
  - 15.9 min [05 The 15-minute path](0-start-here/05-the-15-minute-path.md) can replace the core as a front door.
- Note: Chapter 04 (the clock) and chapter 05 (same is not right) are not in the core. The draft would teach "concurrent", "tombstone" and "Lamport clock" again inside each structure chapter, or the core must grow. This is the cost of option C.

### The eight structure chapters, each standalone

#### 10 Set (written)

- Reader's job: keep a shared set, such as a shopping list, in step.
- Pages, in reading order:
  - [10.01 The setup](3-the-structures/10-set/01-the-setup.md): 4.1 min
  - [10.02 All the options](3-the-structures/10-set/02-all-the-options.md): 6.5 min
  - [10.03 The first ideas](3-the-structures/10-set/03-the-first-ideas.md): 7.9 min
  - [10.04 Operations and arrival](3-the-structures/10-set/04-deltas-and-arrival.md): 11.5 min
  - [10.05 The clash](3-the-structures/10-set/05-the-clash.md): 9.2 min
  - [10.06 Each rule, walked through](3-the-structures/10-set/06-each-rule.md): 19.3 min
  - [10.07 Side by side](3-the-structures/10-set/07-side-by-side.md): 15.0 min
  - [10.08 When to use each](3-the-structures/10-set/08-when-to-use-each.md): 10.3 min
  - [10.09 A server sets the order](3-the-structures/10-set/09-a-server-sets-the-order.md): 7.9 min
  - [10.10 Deletes and hidden rows](3-the-structures/10-set/10-deletes.md): 12.2 min
  - [10.11 In real apps](3-the-structures/10-set/11-in-real-apps.md): 12.5 min
  - [10.12 The market](3-the-structures/10-set/12-the-market.md): 5.3 min
  - [10.13 Edge cases and recap](3-the-structures/10-set/13-edge-cases-and-recap.md): 13.7 min
- Measured: **135.4 min** (13 pages)

#### 11 Flag

- Status: not written. [Chapter page](3-the-structures/11-flag/README.md) is a title card. Its 13 pages say "This page is coming."
- Measured: **0 min** (not written)

#### 12 Register

- Status: not written. [Chapter page](3-the-structures/12-register/README.md) is a title card. Its 13 pages say "This page is coming."
- Measured: **0 min** (not written)

#### 13 Counter

- Status: not written. [Chapter page](3-the-structures/13-counter/README.md) is a title card. Its 13 pages say "This page is coming."
- Measured: **0 min** (not written)

#### 14 Map

- Status: not written. [Chapter page](3-the-structures/14-map/README.md) is a title card. Its 13 pages say "This page is coming."
- Measured: **0 min** (not written)

#### 15 Text

- Status: not written. [Chapter page](3-the-structures/15-text/README.md) is a title card. Its 13 pages say "This page is coming."
- Measured: **0 min** (not written)

#### 16 Tree

- Status: not written. [Chapter page](3-the-structures/16-tree/README.md) is a title card. Its 13 pages say "This page is coming."
- Measured: **0 min** (not written)

#### 17 Graph

- Status: not written. [Chapter page](3-the-structures/17-graph/README.md) is a title card. Its 13 pages say "This page is coming."
- Measured: **0 min** (not written)

### Choosing

- Reader's job: pick a structure, or see when no CRDT fits.
- Pages: not written. Chapters [19](5-choosing/19-outside-crdts/README.md), [20](5-choosing/20-how-to-choose/README.md), [21](5-choosing/21-real-teams/README.md) and [22](5-choosing/22-a-worked-design/README.md) are title cards.
- Measured: **0 min** (not written)

### Words

- Reader's job: look up any official word.
- Pages: not written for the full list ([chapter 23](5-choosing/23-words/README.md) is a title card). The core page [04 The words](0-start-here/04-the-words.md) is the list today.
- Measured: **0 min** (not written; page 04 is counted in the core)

## What a reader pays

- Path "I need one structure": Part 0 (14.0) + core (31.1) + one structure chapter. With Set: **180.5 min**, about 3.0 hours. Without Part 0 and with only the core: 166.5 min.
- The structure chapter is the long part. Set measures 135.4 min, not the 12 minutes of the plan. Option C does not make the whole book fast; the content is the same.

## Totals

| Part | Measured minutes |
|---|---|
| Part 0. How to read | 14.0 |
| Core | 31.1 |
| 10 Set | 135.4 |
| 11 to 17 (seven structures) | 0.0 (not written) |
| Choosing | 0.0 (not written) |
| Words | 0.0 (not written) |
| **Measured total** | **180.5** |

Not written: seven of eight structure chapters (11 Flag, 12 Register, 13 Counter, 14 Map, 15 Text, 16 Tree, 17 Graph), Choosing, and the full Words list. If each missing structure cost what Set costs (135.4), seven would add about 948 minutes. That is a projection, not a measurement.

[⬅️ Previous: The book](README.md) | [📖 Contents](README.md) | [Next ➡️ Part 0: Start here](0-start-here/README.md)
