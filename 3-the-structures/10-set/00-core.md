# 10.00 Set in about 12 minutes

[⬅️ Previous: Chapter 10: Set](README.md) | [📖 Contents](README.md) | [Next ➡️ 01 The setup](01-the-setup.md)

Status: written

About 12 minutes at speaking speed (measured: 12.2).

This page is the short way through the Set chapter. It tells one story, step by step: who does what, and what each phone shows. At the end you know the three clash rules and when to pick each. Every step links to the full page, where it is walked frame by frame.

Ana, Ben and Cara share one shopping list. A list where each thing is in or out, and the order does not matter, is a **set**. Each phone keeps its own copy of the list, a **replica**. The full story starts on [page 01](01-the-setup.md).

## The cards and the ids

Each change is a small card, an **operation**: "+ milk Ana#1" means "add milk". Every card has its own id: the writer's name and the next number. An id like Ana#1 is a **unique tag**; papers call it a **dot**. A delete card has an id too, and it names the ids it removes.

Each phone keeps its cards in an outbox. A phone that gets a card says "got it" (an **acknowledgement**, or **ack**). If a phone has not said "got it" yet, the outbox sends the card again. A card leaves the outbox when every phone said "got it". [Page 04](04-deltas-and-arrival.md) tests it.

## The story

### 1. Who has what <img src="../../assets/badges/the-clash.svg" height="28" alt="The clash">

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** All three phones show bread, milk and eggs. Then all three go offline.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Every phone holds the cards "+ milk Ana#1" and "+ eggs Ben#1". Bread was there from the start.

### 2. Ana adds milk again, at 6:00

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Ana is at home, offline. She plans a cake and adds milk again. Her screen still shows one milk row.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Two milk cards: the old Ana#1 and the new Ana#2.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If a person adds a thing, then the phone makes a new card with a new id, even for a thing already in the list.

### 3. Ben deletes milk, at 7:00

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Ben is in the shop, offline. He buys the milk he sees. He taps the trash can on milk, and milk leaves his screen.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** A delete card: "delete milk Ben#2 (names Ana#1)". It names only Ana#1, the card Ben saw. Ben never saw Ana#2.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If a person deletes a thing, then the delete card names the cards that person saw.

### 4. Cara adds jam, at 8:00. The clash

![Cara adds jam. Now the three phones show three different lists.](pictures/05-the-clash-4-the-clash.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Cara adds jam. The three phones show three different lists.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Three cards wait: "+ milk Ana#2" at 6:00, "delete milk Ben#2 (names Ana#1)" at 7:00, "+ jam Cara#1" at 8:00.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If two cards say different things about one item, then a clash rule must decide.

Ana made her card without seeing Ben's, and Ben made his without seeing Ana's. Such cards are **concurrent**. Concurrent cards about one item are a clash, a **conflict** in papers ([04.01](../../1-the-idea/04-the-clock/01-last-to-arrive.md) names them). Jam is not part of it: nobody else touched jam.
Two adds of the same thing are no clash: a set shows the thing once. [Page 05](05-the-clash.md) walks this with Cara's question: one milk or two?

### 5. The signal comes back

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Each phone sends its new card to every phone.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** All three cards reach all three phones. Each card carries its id and the time its writer made it.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If all phones hold the same cards and use the same rule, then they show the same list.

## Three clash rules on the same cards

Each rule settles the same clash. Jam stays in all three. Only milk differs.

### Rule 1: add wins <img src="../../assets/badges/deltas--add-wins.svg" height="28" alt="Operations > Add wins">

![Each phone looks at the delete card. It names milk Ana#1. Each phone removes Ana#1 and keeps Ana#2 and jam.](pictures/06-each-rule-add-wins-3-each-phone-decides.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Every phone shows bread, eggs, jam and milk.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** The delete card names Ana#1, so each phone removes only Ana#1. Ana#2 stays. Ana#1 becomes a grey row (a **tombstone**): the mark a deleted card leaves on each phone.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If a delete and an add clash, then the delete removes only the cards it names.

A set with this rule is an **add-wins set**, also called an **OR-Set** (observed-remove set): a delete removes only what it has seen. Nothing Ana added is lost.

### Rule 2: remove wins <img src="../../assets/badges/deltas--remove-wins.svg" height="28" alt="Operations > Remove wins">

![Each phone looks at the delete card, Ben#2, and at the has-seen list of each milk add. The card + milk Ana#2 has seen Ana#2 and Ben#1, not Ben#2. Each phone removes Ana#1 and Ana#2. Jam stays.](pictures/06-each-rule-remove-wins-3-each-phone-decides.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Every phone shows bread, eggs and jam. Milk is gone, also Ana's new milk.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Each add card carries a **has seen** list: the last id its writer had seen from each writer. This list is a **version vector**. "+ milk Ana#2" has seen Ana#2 and Ben#1, not Ben#2. So the delete removes Ana#1 and Ana#2. Each phone keeps two grey rows.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If a milk add's has-seen list includes the delete, then that add stays. Else the delete removes it too. Adds of other items, like jam, are not touched.

A set with this rule is a **remove-wins set**. The time does not matter, only the has-seen list.

### Rule 3: last writer wins <img src="../../assets/badges/deltas--last-writer-wins.svg" height="28" alt="Operations > Last writer wins">

![Each phone puts the cards on a time line. Two cards touch milk: Ana's at 6:00 and Ben's at 7:00.](pictures/06-each-rule-last-writer-wins-3-each-phone-decides.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Every phone shows bread, eggs and jam. Milk is gone: Ben's delete at 7:00 was later than Ana's add at 6:00.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** For each item, the phone compares the times of the cards. It does not read the ids. For milk, the delete at 7:00 wins. Each phone keeps one grey row with the time of the delete.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If two cards change the same item, then the card with the later time decides.

This is **last writer wins** (**LWW**). It trusts the clocks. If two cards have the same time, a **tie-break** orders them: the lowest id comes first, names first, then numbers ([Part 1, a tie](../../1-the-idea/04-the-clock/05-a-tie.md)).

### The rules side by side

Change one thing: Ana makes Ana#2 later, at 9:00. Remove wins still removes it, because Ana had not seen the delete. Last writer wins now keeps it, because 9:00 is later than 7:00. The ending moves with the time only for last writer wins. [Page 07](07-side-by-side.md) runs this pair on the same edits, and also the way where phones swap whole lists.

| Rule | Ending on our list (Ana at 6:00) |
|---|---|
| Add wins | Milk stays: Ana's new milk. Jam stays. |
| Remove wins | Milk is gone, also Ana's new milk. Jam stays. |
| Last writer wins | Milk is gone: 7:00 is later than 6:00. Jam stays. |

All phones agree in every row. But each row keeps a different wish. A team must choose the rule on purpose.

## When to use each

[Page 08](08-when-to-use-each.md) walks one scene per rule. Here is the short form.

- **Add wins:** pick it when losing an item is the worse mistake. Ben deletes the milk he bought. Ana's new milk stays, so someone buys milk for the cake.
- **Remove wins:** pick it when a delete must hold against people who did not know about it. The owner deletes Dan from the members list at 9:00. Ben, offline, gives Dan a task at 9:30, which adds Dan again. With add wins, Dan would be back in and could see the list. That is a leak. Apps use remove wins for access and for private data.
- **Last writer wins:** pick it when the latest decision is the truest one. Ben adds butter at 6:00. Ana buys butter and deletes it at 7:00. Her delete is the later decision, so butter is gone. This needs clocks that are right: a phone clock two hours fast would win.

Next: A CRDT fits a shared set. When is a CRDT the wrong tool, and how does a team choose?

---

[⬅️ Previous: Chapter 10: Set](README.md) | [📖 Contents](README.md) | [Next ➡️ 01 The setup](01-the-setup.md)
