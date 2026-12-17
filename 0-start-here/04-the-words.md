# 04 The words: plain word and official term

[⬅️ Previous: 03 The picture key: what each icon and badge means](03-the-picture-key.md) | [📖 Contents](README.md) | [Next ➡️ 05 The 15-minute path](05-the-15-minute-path.md)

Status: written

This book first gives each idea a plain word, like "card". On the page that teaches the idea, it also gives the word that people in the field use, like **operation**.
Papers, libraries and talks use the official words. Learn them here, so you can read those texts later.

Come back to this page when a word is new to you. Each link goes to the page that teaches the word.
The last column is for the lecture path: it links the page of chapter 10 Set that names the word again.

## The words, in the order you meet them

| Plain word in this book | Official term | Taught on | In chapter 10 Set |
|---|---|---|---|
| copy, the list on one phone | **replica** | [0.02 Meet Ana, Ben and Cara](02-meet-ana-ben-and-cara.md) | - |
| card, a small card | **operation** (**op**) | [02.01 The option tree](../1-the-idea/02-three-ways-to-share/01-the-option-tree.md), walked on [03.01](../1-the-idea/03-deltas-and-ids/01-every-action-is-a-delta.md) | [10.04](../3-the-structures/10-set/04-deltas-and-arrival.md) |
| merge the whole lists (way 1b) | **state-based**; the merge is a **join**. Full name **state-based CRDT** (also called **CvRDT**) on [03.05](../1-the-idea/03-deltas-and-ids/05-the-promise-has-a-name.md) | [02.02 Way 1](../1-the-idea/02-three-ways-to-share/02-newest-list-wins.md) | [10.04](../3-the-structures/10-set/04-deltas-and-arrival.md) |
| "the grouping does not matter" | **associative** | [02.02 Way 1](../1-the-idea/02-three-ways-to-share/02-newest-list-wins.md) | - |
| send only the part of the list that changed | **delta-state**; the small part is a **delta**. Full name **delta-state CRDT** on [03.05](../1-the-idea/03-deltas-and-ids/05-the-promise-has-a-name.md) | [02.02 Way 1](../1-the-idea/02-three-ways-to-share/02-newest-list-wins.md) | - |
| a lock: ask first, then edit | **pessimistic locking** | [02.04 Way 2a: a lock](../1-the-idea/02-three-ways-to-share/04-a-lock.md) | - |
| a server that also rewrites edits (not the same as way 2b) | **operational transformation** (**OT**) | [02.05 Way 2b](../1-the-idea/02-three-ways-to-share/05-a-server-sets-the-order.md) | - |
| edit first, combine later | **optimistic replication** | [02.06 Why offline wins](../1-the-idea/02-three-ways-to-share/06-why-offline-wins.md) | - |
| id, written Ana#1 | a **unique tag**; in papers a **dot** | [03.02 The id on every card](../1-the-idea/03-deltas-and-ids/02-the-id.md) | [10.04](../3-the-structures/10-set/04-deltas-and-arrival.md) |
| the writer's name in the id | **replica ID** (Automerge: actor ID; Yjs: clientID) | [03.02 The id on every card](../1-the-idea/03-deltas-and-ids/02-the-id.md) | - |
| "got it" | an **acknowledgement** (**ack**) | [03.03 Apply every card](../1-the-idea/03-deltas-and-ids/03-apply-every-card.md) | [10.04](../3-the-structures/10-set/04-deltas-and-arrival.md) |
| the outbox and "got it": every card reaches every phone | **reliable broadcast** | [03.03 Apply every card](../1-the-idea/03-deltas-and-ids/03-apply-every-card.md) | [10.04](../3-the-structures/10-set/04-deltas-and-arrival.md) |
| the outbox sends a card again, so a card can come twice | **at-least-once delivery** | [0.05 The 15-minute path](05-the-15-minute-path.md), step 4; walked on [03.04](../1-the-idea/03-deltas-and-ids/04-three-tests.md) | - |
| test 1: another order, the same list | **commutative** | [03.04 Three tests](../1-the-idea/03-deltas-and-ids/04-three-tests.md) | [10.04](../3-the-structures/10-set/04-deltas-and-arrival.md) |
| test 3: twice is the same as once | **idempotent** | [03.04 Three tests](../1-the-idea/03-deltas-and-ids/04-three-tests.md) | [10.04](../3-the-structures/10-set/04-deltas-and-arrival.md) |
| same cards, same list | **convergence** | [03.05 The promise has a name](../1-the-idea/03-deltas-and-ids/05-the-promise-has-a-name.md) | [10.04](../3-the-structures/10-set/04-deltas-and-arrival.md) |
| data built to keep that promise | **CRDT** (Conflict-free Replicated Data Type) | [03.05 The promise has a name](../1-the-idea/03-deltas-and-ids/05-the-promise-has-a-name.md) | [10.04](../3-the-structures/10-set/04-deltas-and-arrival.md) |
| send only the change (way 3) | **operation-based CRDT** (also called **CmRDT**) | [03.05 The promise has a name](../1-the-idea/03-deltas-and-ids/05-the-promise-has-a-name.md) | [10.04](../3-the-structures/10-set/04-deltas-and-arrival.md) |
| every card arrives, and same cards give the same list | **strong eventual consistency** | [03.05 The promise has a name](../1-the-idea/03-deltas-and-ids/05-the-promise-has-a-name.md) | - |
| the later time wins | **last writer wins** (**LWW**) | [04.02 A time stamp on each card](../1-the-idea/04-the-clock/02-time-stamps.md) | [10.06](../3-the-structures/10-set/06-each-rule.md) |
| counter clock | **Lamport clock**; its count is a **Lamport timestamp** | [04.04 Other clocks](../1-the-idea/04-the-clock/04-other-clocks.md) | - |
| "Ana saw it, then added" | **happened before** | [04.04 Other clocks](../1-the-idea/04-the-clock/04-other-clocks.md) | - |
| clash: neither person had seen the other's change | the changes are **concurrent**; on one item they are a **conflict** | [04.04 Other clocks](../1-the-idea/04-the-clock/04-other-clocks.md) | [10.05](../3-the-structures/10-set/05-the-clash.md) |
| for each writer, the highest number seen; on an add card, its "has seen" list | **version vector** (Yjs: state vector) | [04.04 Other clocks](../1-the-idea/04-the-clock/04-other-clocks.md), on add cards [05.03](../1-the-idea/05-same-is-not-right/03-a-rule-is-a-choice.md) | [10.06](../3-the-structures/10-set/06-each-rule.md) |
| the mix clock: time of day plus a counter | **hybrid logical clock** (**HLC**) | [04.04 Other clocks](../1-the-idea/04-the-clock/04-other-clocks.md) | - |
| a fixed order: count first, then id | **tie-break**; the one line is a **total order** | [04.05 A tie](../1-the-idea/04-the-clock/05-a-tie.md) | - |
| keep what each person meant | **intention preservation** | [05.02 What each person meant](../1-the-idea/05-same-is-not-right/02-what-each-meant.md) | - |
| clash rule: the rule that settles a clash (add wins, remove wins, last writer wins). Not the tie-break, which only orders equal counts | **conflict resolution rule**; "add-wins semantics" | [05.03 A rule is a choice](../1-the-idea/05-same-is-not-right/03-a-rule-is-a-choice.md) | [10.02](../3-the-structures/10-set/02-all-the-options.md) |
| a set with add wins | **add-wins set**, also **OR-Set** (observed-remove set) | [05.03 A rule is a choice](../1-the-idea/05-same-is-not-right/03-a-rule-is-a-choice.md) | [10.06](../3-the-structures/10-set/06-each-rule.md) |
| a set with remove wins | **remove-wins set** | [05.03 A rule is a choice](../1-the-idea/05-same-is-not-right/03-a-rule-is-a-choice.md) | [10.06](../3-the-structures/10-set/06-each-rule.md) |
| last writer wins on one value; on a set, item by item | **LWW register**; **LWW element set** | [05.03 A rule is a choice](../1-the-idea/05-same-is-not-right/03-a-rule-is-a-choice.md) | [10.06](../3-the-structures/10-set/06-each-rule.md) |
| a set that only grows | **grow-only set** (**G-Set**) | [10.02 All the options](../3-the-structures/10-set/02-all-the-options.md) | [10.02](../3-the-structures/10-set/02-all-the-options.md) |
| grey row, hidden row | **tombstone** | [10.05 The clash](../3-the-structures/10-set/05-the-clash.md) | [10.05](../3-the-structures/10-set/05-the-clash.md) |
| a set where a deleted thing never comes back | **two-phase set** (**2P-Set**) | [10.07 Side by side](../3-the-structures/10-set/07-side-by-side.md) | [10.07](../3-the-structures/10-set/07-side-by-side.md) |
| cleanup of grey rows | **garbage collection** | [10.10 Deletes and hidden rows](../3-the-structures/10-set/10-deletes.md) | [10.10](../3-the-structures/10-set/10-deletes.md) |
| a delete every phone has seen | **causally stable** | [10.10 Deletes and hidden rows](../3-the-structures/10-set/10-deletes.md) | [10.10](../3-the-structures/10-set/10-deletes.md) |
| hold back a card until the cards it depends on arrive | **causal delivery** | [10.13 Edge cases](../3-the-structures/10-set/13-edge-cases-and-recap.md) | [10.13](../3-the-structures/10-set/13-edge-cases-and-recap.md) |
| a value that keeps both clashing values | **multi-value register** (**MV-register**) | [06.00 Two cards clash](../1-the-idea/06-who-decides/00-core.md) | - |
| one of the kept clashing values | **sibling** | [06.00 Two cards clash](../1-the-idea/06-who-decides/00-core.md) | - |
| a count where each phone adds its own, and the counts are summed | **G-Counter** (grow-only counter) | [06.00 Two cards clash](../1-the-idea/06-who-decides/00-core.md) | - |
| most servers agree on one order of cards | **consensus** | [06.00 Two cards clash](../1-the-idea/06-who-decides/00-core.md), walked on [5.00](../5-choosing/00-core.md) | - |
| "3 of 5 servers" | **quorum** | [06.00 Two cards clash](../1-the-idea/06-who-decides/00-core.md) | - |

## One word to watch

In this book, a card is an **operation**. In papers, a **delta** is something else: a small part of a state, which the other phone merges. So never call a card a delta.

On the lecture path, go on to [chapter 10 Set, page 01](../3-the-structures/10-set/01-the-setup.md).

Next: What is the whole idea, told in 15 minutes?

---

[⬅️ Previous: 03 The picture key: what each icon and badge means](03-the-picture-key.md) | [📖 Contents](README.md) | [Next ➡️ 05 The 15-minute path](05-the-15-minute-path.md)
