# 10.04 Deltas and arrival

[⬅️ Previous: 03 The first ideas](03-the-first-ideas.md) | [📖 Contents](README.md) | [Next ➡️ 05 The clash](05-the-clash.md)

Status: written

## Seen it? Skip <img src="../../assets/badges/seen-it-skip.svg" height="28" alt="Seen it? Skip">

Same as in every structure chapter: every add or delete is a delta. Every card has its own id: its writer's name and number. A delete card also names the ids it removes. In any order, through Cara, or twice, the phones end the same.
[Skip to 05 The clash](05-the-clash.md)

![Title card: deltas. A delta is a small card. It says only what one person did.](pictures/04-deltas-and-arrival-0-title.svg)

The first ideas send the whole list. Now each phone sends only **what the person did**.

### 1. Every action is a delta <img src="../../assets/badges/deltas.svg" height="28" alt="Deltas: send only the change">

![Ana adds milk. Ben adds eggs. Later, when milk is on his list too, Ben deletes milk. Each action makes one small card.](pictures/04-deltas-and-arrival-1-every-action.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Ana adds milk. Ben adds eggs. Later, when milk Ana#1 is on his list too, Ben deletes milk. Each action makes one small card.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Three cards: "+ milk Ana#1", "+ eggs Ben#1" and "delete milk Ben#2 (names Ana#1)". A delete goes out as a delete card, an envelope. Like every card, it has its own id, Ben#2: Ben's second card. It also names the card it removes, Ana#1.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If a person acts, then the phone writes one card with only that change. Add, delete and rename are all deltas.

### 2. The id on every card <img src="../../assets/badges/deltas.svg" height="28" alt="Deltas: send only the change">

![One card: "+ milk Ana#1". It holds the change, the name of the person, and a number.](pictures/04-deltas-and-arrival-2-the-id.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** One card: "+ milk Ana#1". It holds the change, the name of the person, and a number.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** The **id** is "Ana#1": Ana's first card. Her next card is Ana#2. Ben's delete card has its own id in the same way, Ben#2.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If a phone makes a card, then it gives the card a new id: the writer's name and the writer's next number. No two cards share an id. A delete card gets an id too.

### 3. Apply every card <img src="../../assets/badges/deltas.svg" height="28" alt="Deltas: send only the change">

![Ana's card goes to Ben. Ben's card goes to Ana. Both phones now show bread, milk and eggs.](pictures/04-deltas-and-arrival-3-apply-every-card.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Ana's card goes to Ben. Ben's card goes to Ana. Both phones now show bread, milk and eggs.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Both phones hold the same two cards: "+ milk Ana#1" and "+ eggs Ben#1".

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If a phone gets a card, then it applies the change. Same cards, same list.

Nothing is lost. Both of our wishes hold: the same list, and every change stays.


![Title card: arrival. Three tests: another order, another way, twice.](pictures/04-deltas-and-arrival-0-title-arrival.svg)

Cards travel in odd ways. Do the phones still agree? Three tests.

### 4. Test 1: another order <img src="../../assets/badges/deltas.svg" height="28" alt="Deltas: send only the change">

![Ana's phone gets milk, then eggs. Ben's phone gets eggs, then milk. Both show bread, milk and eggs.](pictures/04-deltas-and-arrival-4-another-order.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Ana's phone gets milk, then eggs. Ben's phone gets eggs, then milk. Both show bread, milk and eggs.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Both phones hold the same two cards. Only the order they came in differs.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If two phones get the same cards in another order, then they show the same list.

### 5. Test 2: through Cara <img src="../../assets/badges/deltas.svg" height="28" alt="Deltas: send only the change">

![Ana's card goes to Cara first. Cara passes it on to Ben. Ben shows bread, milk and eggs.](pictures/04-deltas-and-arrival-5-through-cara.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Ana's card goes to Cara first. Cara passes it on to Ben. Ben shows bread, milk and eggs.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Ben holds "+ milk Ana#1". It is the same card, whatever way it came.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If a card comes by another way, then the phone shows the same list.

### 6. Test 3: the same card twice <img src="../../assets/badges/deltas.svg" height="28" alt="Deltas: send only the change">

![The card "+ milk Ana#1" reaches Ben twice. Ben's list still shows one milk.](pictures/04-deltas-and-arrival-6-twice.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** The card "+ milk Ana#1" reaches Ben twice. Ben's list still shows one milk.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Ben's phone already holds Ana#1. It sees the same id and ignores the second copy.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If a card comes twice, then the phone applies it once.


## The promise has a name

In all three tests, the phones end with the same list. This promise has a name: **convergence**.
Data built to keep this promise is a **CRDT**: a way to store data so phones can combine changes by themselves.
The letters stand for "Conflict-free Replicated Data Type" ([crdt.tech](https://crdt.tech/), read on the site's page).

<sub>Small print: the maths names of the three tests are commutative (test 1), associative (test 2) and idempotent (test 3).</sub>

Next: What happens when two deltas clash?

---

[⬅️ Previous: 03 The first ideas](03-the-first-ideas.md) | [📖 Contents](README.md) | [Next ➡️ 05 The clash](05-the-clash.md)
