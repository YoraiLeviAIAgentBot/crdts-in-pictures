# 04.04 Other clocks

[⬅️ Previous: 03 When phone clocks are wrong](03-wrong-clocks.md) | [📖 Contents](README.md) | [Next ➡️ 05 A tie: the same time](05-a-tie.md)

Status: written

![Title card: other clocks. A counter clock cannot run fast or slow. But it can tie.](pictures/04-other-clocks-0-title.svg)

On page 03, a wall clock ran fast, and the wrong card won. A phone can write another kind of clock on a card: a **counter clock**.
This page walks the counter clock on the milk, in two cases. In case 1, Ana sees Ben's delete before she adds milk. In case 2, she does not.
As before, a phone reads each card only as "milk on" or "milk off".

### 1. A counter clock <img src="../../assets/badges/deltas--last-writer-wins.svg" height="28" alt="Operations > Last writer wins">

![Three boxes: 1, then 2, then 3. Each step adds one. The counter never reads the time of day.](pictures/04-other-clocks-1-counter-clock.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Three boxes: 1, then 2, then 3. Each step adds one. The counter never reads the time of day.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Each card carries one number, its **count**. A new card gets one more than the highest count the phone has seen. The phones compare counts the way they compared times: the higher count wins.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If a phone writes a count on a card, then the count is one more than the highest count the phone has seen.

Real apps use this. In Automerge, a library for shared data, "operation IDs are lamport timestamps": a counter and the writer's id ([Automerge binary format](https://automerge.org/automerge-binary-format-spec/), read on the project's own page).

The counter clock is a **Lamport clock**, after Leslie Lamport. He described it in 1978, in "Time, Clocks, and the Ordering of Events in a Distributed System" ([his list of papers](https://lamport.azurewebsites.net/pubs/pubs.html), the entry read, the paper not read). The count on a card is its **Lamport timestamp**.

### 2. Ben deletes milk <img src="../../assets/badges/deltas--last-writer-wins.svg" height="28" alt="Operations > Last writer wins">

![Ben's phone has seen two cards: "+ milk Ana#1" with count 1 and "+ eggs Ben#1" with count 1. The highest is 1. Ben deletes milk. His card gets count 2.](pictures/04-other-clocks-2-ben-counts.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Ben's phone has seen two cards: "+ milk Ana#1" with count 1 and "+ eggs Ben#1" with count 1. The highest is 1. Ben deletes milk. His card gets count 2.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Ben's card is "delete milk Ben#2 (names Ana#1)", count 2. One plus the highest count his phone has seen: 1 + 1 = 2.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If a phone makes a card, then the card's count is one more than the highest count the phone has seen.

The count is a new number. It is not the #number in the id. The #number counts only one person's own cards. The count counts every card the phone has seen. Here both are 2 by chance: Ben#2 is Ben's second card, and count 2 comes from 1 + 1.
The chapter 03 cards both have count 1: Ana and Ben made them offline, each without seeing the other card.

### 3. Case 1, step 1: Ben's delete reaches every phone <img src="../../assets/badges/deltas--last-writer-wins.svg" height="28" alt="Operations > Last writer wins">

![In case 1, all phones are online. Ben's delete card, with count 2, reaches Ana and Cara. Milk leaves Ana's screen and Cara's screen. Ben's screen shows no milk already.](pictures/04-other-clocks-3-case1-delete-arrives.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** In case 1, all phones are online. Ben's delete card, with count 2, reaches Ana and Cara. Milk leaves Ana's screen and Cara's screen. Ben's screen shows no milk already.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Every phone now holds Ben's card with count 2. So Ana's phone has now seen count 2.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If a phone gets a card, then it applies it, and it remembers the card's count.

### 4. Case 1, step 2: Ana adds milk again <img src="../../assets/badges/deltas--last-writer-wins.svg" height="28" alt="Operations > Last writer wins">

![Ana sees that milk is gone. She needs more milk for a cake, so she adds milk again. Milk is back on her screen.](pictures/04-other-clocks-4-case1-ana-adds.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Ana sees that milk is gone. She needs more milk for a cake, so she adds milk again. Milk is back on her screen.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Ana's card is "+ milk Ana#2", count 3. Her phone has seen count 2, so 2 + 1 = 3.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If a phone saw a card, then its next card always gets a higher count.

### 5. Case 1, step 3: the same list on every phone <img src="../../assets/badges/deltas--last-writer-wins.svg" height="28" alt="Operations > Last writer wins">

![Ana's card, count 3, reaches Ben and Cara. 3 is more than 2, so Ana's add wins. Milk comes back on Ben's and Cara's screens. Every phone shows bread, eggs and milk.](pictures/04-other-clocks-5-case1-the-end.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Ana's card, count 3, reaches Ben and Cara. 3 is more than 2, so Ana's add wins. Milk comes back on Ben's and Cara's screens. Every phone shows bread, eggs and milk.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Every phone holds both cards: "delete milk Ben#2 (names Ana#1)" with count 2 and "+ milk Ana#2" with count 3. Every phone keeps Ana's card as the winner for milk.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If one card has a higher count, then it wins on every phone.

This is the order that really happened: Ben deleted, Ana saw it, then Ana added. The counter gets it right, whatever the wall clocks say.

Papers say that Ben's delete **happened before** Ana's add: Ana had seen the delete when she made her card.

### 6. Case 2: Ana did not see it. A tie <img src="../../assets/badges/deltas--last-writer-wins.svg" height="28" alt="Operations > Last writer wins">

![Ana was offline. Her phone never saw Ben's delete card. It has seen only count 1, so her new card gets count 2. Ben's card also has count 2.](pictures/04-other-clocks-6-case2-a-tie.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Ana was offline. Her phone never saw Ben's delete card. It has seen only count 1, so her new card gets count 2. Ben's card also has count 2.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Ana's card is "+ milk Ana#2", count 2. Ben's card is "delete milk Ben#2 (names Ana#1)", count 2. The counts are equal. Ben's card reached Cara at once, because Cara is online.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If two phones make cards without seeing each other's card, then the cards can get the same count.

A counter clock cannot run fast or slow. But it can say "later" only about cards a phone has seen.
When neither phone saw the other card, there is no "first" the phones can know. The counts tie, and "the higher count wins" cannot pick a card.

Two such cards are **concurrent**: neither writer had seen the other's card. Concurrent cards about the same item are a **conflict**. This book calls it a **clash**.

A count alone cannot show that two cards are concurrent. A card can carry more: for each writer, the highest number its phone has seen. That list is a **version vector**. Yjs calls it a state vector (second-hand, from its documentation).

- Ana's card carries {Ana: 2, Ben: 1}. It is her second card, and her phone has seen Ben#1.
- Ben's card carries {Ana: 1, Ben: 2}. It is his second card, and his phone has seen Ana#1.
- Each list is higher in one place. So neither writer had seen the other's card: the cards are concurrent.
How does case 2 end? [Page 05](05-a-tie.md) walks this same tie, count 2 against count 2, step by step. The end: Ana's card wins, and every phone shows milk.

Page 03 had the same edits as case 2: Ana was offline and did not see Ben's delete. So with a counter clock, page 03 also ends in a tie, and the tie-break of page 05 picks Ana's card. Milk stays.
That matches what really happened on page 03: Ana added after Ben deleted. But it matches only by luck. The tie-break picks Ana because A comes before B, not because her edit was later. If Ben's name sorted first, milk would go.

Some databases mix both clocks, in a **hybrid logical clock** (HLC). CockroachDB, a database, "implements hybrid-logical clocks (HLC)" ([CockroachDB: transaction layer](https://docs.cockroachlabs.com/docs/stable/architecture/transaction-layer), read on the vendor's page). Such a clock writes the time of day, plus a counter. It still reads the phone clock, so a fast phone clock still makes its cards look later, as on page 03. This book does not walk the mix clock.

Next: What if two cards have the same time?

---

[⬅️ Previous: 03 When phone clocks are wrong](03-wrong-clocks.md) | [📖 Contents](README.md) | [Next ➡️ 05 A tie: the same time](05-a-tie.md)
