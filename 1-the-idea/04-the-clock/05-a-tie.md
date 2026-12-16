# 04.05 A tie: the same time

[⬅️ Previous: 04 Other clocks](04-other-clocks.md) | [📖 Contents](README.md) | [Next ➡️ Chapter 05: Same is not right](../05-same-is-not-right/README.md)

Status: written

![Title card: a tie, the same time. Two cards with the same time. A fixed order picks one.](pictures/05-a-tie-0-title.svg)

Two cards can carry the same time. With a counter clock, this happens often, as on [page 04](04-other-clocks.md). With a wall clock, it is rare, but it can happen.
Then "the later card wins" cannot pick a card. The app needs one fixed way to pick, the same on every phone.
The badge says "lowest id wins". On this page, the part of the id that is compared is the writer's name. Ana sorts before Ben.

### 1. The same time <img src="../../assets/badges/tie-break.svg" height="28" alt="Tie-break: lowest id wins">

![Ana and Ben are offline. Ana adds milk at 7:00. Ben deletes milk at 7:00, the same minute. The two cards sit side by side with an equal sign.](pictures/05-a-tie-1-same-time.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Ana and Ben are offline. Ana adds milk at 7:00. Ben deletes milk at 7:00, the same minute. The two cards sit side by side with an equal sign.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Ana's card is "+ milk Ana#2" at 7:00. Ben's card is "delete milk (names Ana#1)" at 7:00.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If two cards have the same time, then the later card cannot be found. Neither is later.

### 2. The cards travel <img src="../../assets/badges/tie-break.svg" height="28" alt="Tie-break: lowest id wins">

![The phones come back online. Every phone now holds both cards, before it picks a winner. So the screens have not changed yet: Ana's and Cara's phones still show milk, Ben's does not.](pictures/05-a-tie-2-cards-travel.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** The phones come back online. Every phone now holds both cards, before it picks a winner. So the screens have not changed yet: Ana's and Cara's phones still show milk, Ben's does not.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Every phone holds "+ milk Ana#2" at 7:00 and "delete milk (names Ana#1)" at 7:00.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If a phone gets a card, then it keeps the card and its time. Then it must pick a winner for milk.

### 3. Each phone sorts the names <img src="../../assets/badges/tie-break.svg" height="28" alt="Tie-break: lowest id wins">

![The times are equal. Every phone sorts the names of the two writers: Ana comes before Ben. Ana's card wins. Ben's card loses.](pictures/05-a-tie-3-sort-the-names.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** The times are equal. Every phone sorts the names of the two writers: Ana comes before Ben. Ana's card wins. Ben's card loses.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Ana's card wins on every phone. The name is the first part of an id. A delete card has no id of its own, so the phone uses the name of its sender, Ben.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If two cards have the same time, then the card whose writer's name sorts first wins.

This fixed order is a **tie-break**. Every phone sorts the same names the same way, so every phone picks the same card.
Real apps use the writer's id, not a first name. Automerge, for example, compares the counter first, then the writer's id when the counters are equal ([Automerge binary format](https://automerge.org/automerge-binary-format-spec/), read on the project's own page).

### 4. The same list on every phone <img src="../../assets/badges/tie-break.svg" height="28" alt="Tie-break: lowest id wins">

![Every phone shows bread, milk and eggs. Milk comes back on Ben's phone.](pictures/05-a-tie-4-the-end.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Every phone shows bread, milk and eggs. Milk comes back on Ben's phone.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Every phone keeps "+ milk Ana#2" at 7:00 as the winner for milk.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If every phone uses the same tie-break, then a tie ends the same on every phone.

Ana's card did not win because Ana was right. It won only because A comes before B. The rule is fixed, not fair.

Now the phones always agree: by time, and by name when the times tie.

Next: Now all phones agree. Is that the end?

---

[⬅️ Previous: 04 Other clocks](04-other-clocks.md) | [📖 Contents](README.md) | [Next ➡️ Chapter 05: Same is not right](../05-same-is-not-right/README.md)
