# 04.05 A tie: the same time

[⬅️ Previous: 04 Other clocks](04-other-clocks.md) | [📖 Contents](README.md) | [Next ➡️ Chapter 05: Same is not right](../05-same-is-not-right/README.md)

Status: written

![Title card: a tie, the same time. Two cards with the same count. The lower id wins.](pictures/05-a-tie-0-title.svg)

Page 04, case 2, ended in a tie. Ana's card and Ben's card both have count 2. This page walks that same tie to the end.
A count is the time a counter clock writes. So "the same count" is "the same time". Wall clocks can tie too, when two edits happen in the same minute. It is rare, and the same tie-break settles it.
"The higher count wins" cannot pick a card here. The app needs one fixed way to pick, the same on every phone.
The fixed way uses the id that [every card carries](../03-deltas-and-ids/02-the-id.md): its writer's name and number. The badge sign "1 < 2" means: a fixed order, and the lowest comes first.

### 1. The same count <img src="../../assets/badges/tie-break.svg" height="28" alt="Tie-break: lowest id wins">

![Ana is offline. Her card + milk Ana#2 has count 2. Ben is online. His card delete milk Ben#2 (names Ana#1) has count 2. An equal sign stands between them.](pictures/05-a-tie-1-same-time.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Ana is offline. Her card + milk Ana#2 has count 2. Ben is online. His card delete milk Ben#2 (names Ana#1) has count 2. An equal sign stands between them.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Ana's card is "+ milk Ana#2", count 2. Ben's card is "delete milk Ben#2 (names Ana#1)", count 2. Each card has its own id: Ana#2 and Ben#2.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If two cards have the same count, then the later card cannot be found. Neither is later.

### 2. Before Ana is back <img src="../../assets/badges/tie-break.svg" height="28" alt="Tie-break: lowest id wins">

![Ana's phone shows bread, milk and eggs. Ben's and Cara's phones show bread and eggs.](pictures/05-a-tie-2-cards-travel.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Ana's phone shows bread, milk and eggs. Ben's and Cara's phones show bread and eggs.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Ana's phone holds her own card. It is still offline. Ben's phone holds his own card. Cara is online, so Ben's card reached her, and milk left her screen.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If a phone gets a card, then it applies it at once.

### 3. Ana is back: each phone compares the ids <img src="../../assets/badges/tie-break.svg" height="28" alt="Tie-break: lowest id wins">

![Each phone now holds both cards, with count 2 each. Each phone compares the ids: Ana#2 comes before Ben#2. Ana's card wins. Ben's card loses.](pictures/05-a-tie-3-sort-the-names.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Each phone now holds both cards, with count 2 each. Each phone compares the ids: Ana#2 comes before Ben#2. Ana's card wins. Ben's card loses.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Ana's phone is back online, and the two cards cross. Every phone does the same: it compares the two ids. First it compares the writers' names: A comes before B. So Ana#2 is the lower id. Every card carries its own id, so every phone compares the same two ids, whatever way the cards came.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If two cards have the same count, then the card with the lower id wins. Compare the writers' names first. If the names are the same, then compare the numbers.

This fixed order is a **tie-break**. Every phone sorts the same ids the same way, so every phone picks the same card.

Count first, then id, puts every card in one line, the same on every phone. Papers call such a line a **total order**.
Two cards of one writer never tie on the count. Each new card from one phone gets a higher count than the last. So on this page, the names always decide.
Real apps use the writer's id, a long code, not a first name. Automerge, for example, compares the counter first, then the writer's id when the counters are equal ([Automerge binary format](https://automerge.org/automerge-binary-format-spec/), read on the project's own page).

### 4. The same list on every phone <img src="../../assets/badges/tie-break.svg" height="28" alt="Tie-break: lowest id wins">

![Every phone shows bread, milk and eggs. Milk comes back on Ben's and Cara's phones.](pictures/05-a-tie-4-the-end.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Every phone shows bread, milk and eggs. Milk comes back on Ben's and Cara's phones.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Every phone keeps "+ milk Ana#2", count 2, as the winner for milk.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If every phone uses the same tie-break, then a tie ends the same on every phone.

Ana's card did not win because Ana was right. It won only because A comes before B. The rule is fixed, not fair.

Now the phones always agree: by count, and by id when the counts tie.

Next: Now all phones agree. Is that the end?

---

[⬅️ Previous: 04 Other clocks](04-other-clocks.md) | [📖 Contents](README.md) | [Next ➡️ Chapter 05: Same is not right](../05-same-is-not-right/README.md)
