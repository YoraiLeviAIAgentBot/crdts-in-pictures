# 10.06 Each rule, walked through

[⬅️ Previous: 05 The clash](05-the-clash.md) | [📖 Contents](README.md) | [Next ➡️ 07 Side by side](07-side-by-side.md)

Status: written

![Title card: each rule, walked through. The same clash, settled by each clash rule, step by step.](pictures/06-each-rule-0-title.svg)

Each section takes the clash of page 05 and settles it with one clash rule.
Frames 1 and 2 are the same for every rule. The rule changes frames 3 and 4.

## Rule 1: add wins <img src="../../assets/badges/deltas--add-wins.svg" height="28" alt="Operations > Add wins">

Add wins reads the delete card word for word. It removes only what Ben saw.
A set with this rule is an **add-wins set**, also called an **OR-Set** (observed-remove set): a delete removes only the adds it has seen.

The rule in one line: If a delete and an add clash, then the delete removes only the cards it names.

### 1. Who has what <img src="../../assets/badges/deltas--add-wins.svg" height="28" alt="Operations > Add wins">

![All three phones are offline. Ana's phone shows bread, milk and eggs. Ben's phone shows bread and eggs. Cara's phone shows bread, milk, eggs and jam.](pictures/06-each-rule-add-wins-1-who-has-what.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** All three phones are offline. Ana's phone shows bread, milk and eggs. Ben's phone shows bread and eggs. Cara's phone shows bread, milk, eggs and jam.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Each phone holds one new card: Ana "+ milk Ana#2", Ben "delete milk Ben#2 (names Ana#1)", Cara "+ jam Cara#1".

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If phones hold different cards, then they show different lists.

### 2. The cards travel <img src="../../assets/badges/deltas--add-wins.svg" height="28" alt="Operations > Add wins">

![The signal comes back. Each phone sends its new card to every phone.](pictures/06-each-rule-add-wins-2-cards-travel.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** The signal comes back. Each phone sends its new card to every phone.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Three cards travel: "+ milk Ana#2" at 6:00, "delete milk Ben#2 (names Ana#1)" at 7:00, "+ jam Cara#1" at 8:00. Each card carries its id and its time.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If a phone gets a card, then it keeps the card and its id.

### 3. Each phone decides <img src="../../assets/badges/deltas--add-wins.svg" height="28" alt="Operations > Add wins">

![Each phone looks at the delete card. It names milk Ana#1. Each phone removes Ana#1 and keeps Ana#2 and jam.](pictures/06-each-rule-add-wins-3-each-phone-decides.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Each phone looks at the delete card. It names milk Ana#1. Each phone removes Ana#1 and keeps Ana#2 and jam.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Removed: milk Ana#1. Kept: "+ milk Ana#2" and "+ jam Cara#1".

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If a delete card does not name a card, then that card stays.

Why does Ana#2 stay? Ben never saw it. His delete card cannot name a card he never saw.

### 4. The end <img src="../../assets/badges/deltas--add-wins.svg" height="28" alt="Operations > Add wins">

![Every phone shows bread, eggs, jam and milk. Milk stays on every phone.](pictures/06-each-rule-add-wins-4-the-end.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Every phone shows bread, eggs, jam and milk. Milk stays on every phone.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Every phone holds the same three cards: "+ eggs Ben#1", "+ milk Ana#2" and "+ jam Cara#1". Ana#1 is gone, as Ben asked. Each phone keeps one grey row: milk Ana#1 was deleted.

The delete card Ben#2 is not kept. Each phone applied it. It left the outboxes when every phone said "got it". The grey row is what stays. Page [10](10-deletes.md) shows why.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If a delete removes only what its writer saw, then nothing Ana added is lost.

## Rule 2: remove wins <img src="../../assets/badges/deltas--remove-wins.svg" height="28" alt="Operations > Remove wins">

Remove wins reads the delete card as "no milk". It removes the cards it names. It also removes every milk add made without knowing about the delete.
A set with this rule is a **remove-wins set**.

How does a phone know what Ana knew? Each add card carries one more field: **has seen**. It lists, for each writer, the last id the writer's phone had seen when it made the card.
"+ milk Ana#2" has seen Ana#2 and Ben#1. "Ben#1" means Ben's cards up to Ben#1. Cara made no card before jam, so she is not on the list.
This list is a **version vector**. [Part 1, chapter 04, page 04](../../1-the-idea/04-the-clock/04-other-clocks.md) teaches it. Every add card carries it. Only remove wins reads it here.

The rule in one line: If an add of the same item has a has-seen list that includes the delete, then that add stays. Else the delete removes it too. Adds of other items are not touched.

### 1. Who has what <img src="../../assets/badges/deltas--remove-wins.svg" height="28" alt="Operations > Remove wins">

![All three phones are offline. Ana's phone shows bread, milk and eggs. Ben's phone shows bread and eggs. Cara's phone shows bread, milk, eggs and jam.](pictures/06-each-rule-remove-wins-1-who-has-what.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** All three phones are offline. Ana's phone shows bread, milk and eggs. Ben's phone shows bread and eggs. Cara's phone shows bread, milk, eggs and jam.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Each phone holds one new card: Ana "+ milk Ana#2", Ben "delete milk Ben#2 (names Ana#1)", Cara "+ jam Cara#1".

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If phones hold different cards, then they show different lists.

### 2. The cards travel <img src="../../assets/badges/deltas--remove-wins.svg" height="28" alt="Operations > Remove wins">

![The signal comes back. Each phone sends its new card to every phone.](pictures/06-each-rule-remove-wins-2-cards-travel.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** The signal comes back. Each phone sends its new card to every phone.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Three cards travel: "+ milk Ana#2" at 6:00, "delete milk Ben#2 (names Ana#1)" at 7:00, "+ jam Cara#1" at 8:00. Each card carries its id and its time.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If a phone gets a card, then it keeps the card and its id.

### 3. Each phone decides <img src="../../assets/badges/deltas--remove-wins.svg" height="28" alt="Operations > Remove wins">

![Each phone looks at the delete card, Ben#2, and at the has-seen list of each milk add. The card + milk Ana#2 has seen Ana#2 and Ben#1, not Ben#2. Each phone removes Ana#1 and Ana#2. Jam stays.](pictures/06-each-rule-remove-wins-3-each-phone-decides.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Each phone looks at the delete card, Ben#2, and at the has-seen list of each milk add. The card "+ milk Ana#2" has seen Ana#2 and Ben#1, not Ben#2. Each phone removes Ana#1 and Ana#2. Jam stays.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Removed: milk Ana#1, which the delete names, and "+ milk Ana#2", which has seen only up to Ben#1. Kept: "+ jam Cara#1". Jam has its own has-seen list, Ana#1, Ben#1 and Cara#1, but nobody deleted jam.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If an add of the same item has a has-seen list that includes the delete, then that add stays. Else the delete removes it too. Adds of other items are not touched.

Ana made Ana#2 at 6:00, offline. Her phone had seen Ben's cards only up to Ben#1. The delete is Ben#2, so it is not on her list. So remove wins removes Ana#2 too.
An add made after its writer saw the delete is not removed. Page [13, edge case 2](13-edge-cases-and-recap.md) shows one: Ben deletes rice, then adds it again.

### 4. The end <img src="../../assets/badges/deltas--remove-wins.svg" height="28" alt="Operations > Remove wins">

![Every phone shows bread, eggs and jam. Milk is gone on every phone, also Ana's new milk.](pictures/06-each-rule-remove-wins-4-the-end.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Every phone shows bread, eggs and jam. Milk is gone on every phone, also Ana's new milk.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Every phone holds the same two cards: "+ eggs Ben#1" and "+ jam Cara#1". No milk card is left. Each phone keeps two grey rows: milk Ana#1 and milk Ana#2 were deleted.

The delete card Ben#2 is not kept. Each phone applied it. It left the outboxes when every phone said "got it".

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If a delete also removes the adds made without knowing about it, then Ana's new milk is lost too.

## Rule 3: last writer wins <img src="../../assets/badges/deltas--last-writer-wins.svg" height="28" alt="Operations > Last writer wins">

Last writer wins does not read the ids. For each item, it compares the times of the cards.
Last writer wins is **LWW** for short. A set with this rule, item by item, is an **LWW element set**.

The rule in one line: If two cards change the same item, then the card with the later time decides.

### 1. Who has what <img src="../../assets/badges/deltas--last-writer-wins.svg" height="28" alt="Operations > Last writer wins">

![All three phones are offline. Ana's phone shows bread, milk and eggs. Ben's phone shows bread and eggs. Cara's phone shows bread, milk, eggs and jam.](pictures/06-each-rule-last-writer-wins-1-who-has-what.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** All three phones are offline. Ana's phone shows bread, milk and eggs. Ben's phone shows bread and eggs. Cara's phone shows bread, milk, eggs and jam.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Each phone holds one new card: Ana "+ milk Ana#2", Ben "delete milk Ben#2 (names Ana#1)", Cara "+ jam Cara#1".

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If phones hold different cards, then they show different lists.

### 2. The cards travel <img src="../../assets/badges/deltas--last-writer-wins.svg" height="28" alt="Operations > Last writer wins">

![The signal comes back. Each phone sends its new card to every phone.](pictures/06-each-rule-last-writer-wins-2-cards-travel.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** The signal comes back. Each phone sends its new card to every phone.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Three cards travel: "+ milk Ana#2" at 6:00, "delete milk Ben#2 (names Ana#1)" at 7:00, "+ jam Cara#1" at 8:00. Each card carries its id and its time.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If a phone gets a card, then it keeps the card and its time.

### 3. Each phone decides <img src="../../assets/badges/deltas--last-writer-wins.svg" height="28" alt="Operations > Last writer wins">

![Each phone puts the cards on a time line. Two cards touch milk: Ana's at 6:00 and Ben's at 7:00.](pictures/06-each-rule-last-writer-wins-3-each-phone-decides.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Each phone puts the cards on a time line. Two cards touch milk: Ana's at 6:00 and Ben's at 7:00.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** For milk, Ben's delete at 7:00 wins. Ana's add at 6:00 loses. Jam has one card only, so it stays.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If two cards touch one item, then the later card decides. Here the later card is a delete, so milk goes.

### 4. The end <img src="../../assets/badges/deltas--last-writer-wins.svg" height="28" alt="Operations > Last writer wins">

![Every phone shows bread, eggs and jam. Milk is gone: Ben's delete at 7:00 was later.](pictures/06-each-rule-last-writer-wins-4-the-end.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Every phone shows bread, eggs and jam. Milk is gone: Ben's delete at 7:00 was later.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Every phone holds the same two cards: "+ eggs Ben#1" and "+ jam Cara#1". No milk card is left. For milk, each phone keeps one grey row with the time of the delete: milk was deleted at 7:00. A late milk card with an earlier time still loses to it.

The delete card Ben#2 is not kept. Each phone applied it. It left the outboxes when every phone said "got it".

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If the later edit decides, then other times give another ending. Page 07 shows it.

## Also: a set that only grows (no clash rule) <img src="../../assets/badges/deltas--only-grows.svg" height="28" alt="Operations > Only grows">

Only grows takes the delete away. Then there is no clash to settle.

The rule in one line: If nobody can delete, then nothing can clash.

### 1. No trash can <img src="../../assets/badges/deltas--only-grows.svg" height="28" alt="Operations > Only grows">

![Ben's phone shows bread, milk and eggs. It has no trash can. Ben cannot delete milk.](pictures/06-each-rule-only-grows-1-no-trash-can.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Ben's phone shows bread, milk and eggs. It has no trash can. Ben cannot delete milk.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Only add cards exist: "+ milk Ana#2" and "+ jam Cara#1". Ben sends nothing.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If a list only grows, then a phone can only add.

### 2. The end <img src="../../assets/badges/deltas--only-grows.svg" height="28" alt="Operations > Only grows">

![The two add cards travel. Every phone shows bread, milk, eggs and jam.](pictures/06-each-rule-only-grows-2-the-end.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** The two add cards travel. Every phone shows bread, milk, eggs and jam.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Every phone holds the same add cards.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If nothing can be deleted, then nothing is lost. But the list only gets longer.

Only grows fits things that must never go, like a log of who joined.

Next: Two rules look alike. How do they differ?

---

[⬅️ Previous: 05 The clash](05-the-clash.md) | [📖 Contents](README.md) | [Next ➡️ 07 Side by side](07-side-by-side.md)
