# 04.04 Other clocks

[⬅️ Previous: 03 When phone clocks are wrong](03-wrong-clocks.md) | [📖 Contents](README.md) | [Next ➡️ 05 A tie: the same time](05-a-tie.md)

Status: written

![Title card: other clocks. A wall clock, a counter clock, and a mix of both.](pictures/04-other-clocks-0-title.svg)

A wall clock can run fast or slow. There are other clocks a phone can write on a card. This page shows three, then walks the counter clock on the milk.

### 1. Three kinds of clock <img src="../../assets/badges/deltas--last-writer-wins.svg" height="28" alt="Deltas > Last writer wins">

![Three tiles: a wall clock, a counter clock and a mix of both. Each shows what it writes and what it does.](pictures/04-other-clocks-1-three-clocks.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Three tiles: a wall clock, a counter clock and a mix of both. Each shows what it writes and what it does.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Each card carries one of these as its time. The phones compare them as before: the later one wins.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If a phone writes a clock on a card, then every phone compares that clock the same way.

- 🕓 **Wall clock.** The time of day on the phone. It can run fast or slow, as on [page 03](03-wrong-clocks.md). Example: Apache Cassandra settles clashes by last writer wins, with a time from the client or from a server clock ([Apache Cassandra: Dynamo](https://cassandra.apache.org/doc/latest/cassandra/architecture/dynamo.html), read on the vendor's page).
- 🔢 **Counter clock.** One number. A new card gets one more than the highest number the phone has seen. It never reads the time of day. Example: in Automerge, a library for shared data, "operation IDs are lamport timestamps": a counter and the writer's id ([Automerge binary format](https://automerge.org/automerge-binary-format-spec/), read on the project's own page).
- 🕓➕ **A mix of both.** The time of day, plus a counter for edits at the same moment. It never goes back below a time it has seen. A fast phone clock still makes it run ahead. Example: CockroachDB, a database, "implements hybrid-logical clocks (HLC)" ([CockroachDB: transaction layer](https://docs.cockroachlabs.com/docs/stable/architecture/transaction-layer), read on the vendor's page).

<sub>Small print: the counter clock is called a Lamport clock, after Leslie Lamport. He described it in 1978, in "Time, Clocks, and the Ordering of Events in a Distributed System" ([his list of papers](https://lamport.azurewebsites.net/pubs/pubs.html), the entry read, the paper not read). The mix is called a hybrid logical clock.</sub>

### 2. A counter clock: Ben deletes milk <img src="../../assets/badges/deltas--last-writer-wins.svg" height="28" alt="Deltas > Last writer wins">

![Ben's phone has seen two cards: "+ milk Ana#1" with count 1 and "+ eggs Ben#1" with count 1. The highest is 1. Ben deletes milk. His card gets count 2.](pictures/04-other-clocks-2-ben-counts.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Ben's phone has seen two cards: "+ milk Ana#1" with count 1 and "+ eggs Ben#1" with count 1. The highest is 1. Ben deletes milk. His card gets count 2.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Ben's card is "delete milk (names Ana#1)", count 2. One plus the highest count his phone has seen: 1 + 1 = 2.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If a phone makes a card, then the card's count is one more than the highest count the phone has seen.

The count is a new number. It is not the #number in the id. The #number counts only one person's own cards. The count counts every card the phone has seen. If the chapter 03 cards had carried counts, both would have count 1: Ana and Ben made them offline, each without seeing the other card.

### 3. Case 1: Ana saw the delete card <img src="../../assets/badges/deltas--last-writer-wins.svg" height="28" alt="Deltas > Last writer wins">

![Ana is online. Her phone gets Ben's delete card, with count 2, and milk leaves her screen. Then she adds milk again. Her new card gets count 3. Every phone shows bread, milk and eggs.](pictures/04-other-clocks-3-ana-saw-it.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Ana is online. Her phone gets Ben's delete card, with count 2, and milk leaves her screen. Then she adds milk again. Her new card gets count 3. Every phone shows bread, milk and eggs.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Ana's card is "+ milk Ana#2", count 3. Ben's card has count 2. 3 is more than 2, so Ana's add wins on every phone.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If a phone saw a card, then its next card always gets a higher count.

This is the order that really happened: Ben deleted, Ana saw it, then Ana added. The counter gets it right, whatever the wall clocks say. The counter does not read the time of day.

### 4. Case 2: Ana did not see it. A tie <img src="../../assets/badges/deltas--last-writer-wins.svg" height="28" alt="Deltas > Last writer wins">

![Ana was offline. Her phone never saw Ben's delete card. It has seen only count 1, so her new card gets count 2. Both cards have count 2.](pictures/04-other-clocks-4-a-tie.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Ana was offline. Her phone never saw Ben's delete card. It has seen only count 1, so her new card gets count 2. Both cards have count 2.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Ana's card is "+ milk Ana#2", count 2. Ben's card is "delete milk (names Ana#1)", count 2. The counts are equal.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If two phones make cards without seeing each other's card, then the cards can get the same count.

A counter clock cannot run fast or slow. But it can say "later" only about cards a phone has seen.
When neither phone saw the other card, there is no "first" the phones can know. The counts can tie.

Page 03 is case 2: Ana was offline and did not see Ben's delete. So a counter clock does not fix page 03. It gives a tie, and [page 05](05-a-tie.md) settles the tie.

Next: What if two cards have the same time?

---

[⬅️ Previous: 03 When phone clocks are wrong](03-wrong-clocks.md) | [📖 Contents](README.md) | [Next ➡️ 05 A tie: the same time](05-a-tie.md)
