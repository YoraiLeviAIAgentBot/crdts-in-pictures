# 10.04 Operations and arrival

[⬅️ Previous: 03 The first ideas](03-the-first-ideas.md) | [📖 Contents](README.md) | [Next ➡️ 05 The clash](05-the-clash.md)

Status: written

## Seen it? Skip <img src="../../assets/badges/seen-it-skip.svg" height="28" alt="Seen it? Skip">

Same as in every structure chapter: every add or delete is an operation. Every card has its own id: its writer's name and number. A delete card also names the ids it removes. A card waits in the outbox until every other phone said "got it". In any order, through Cara, or twice, the phones end the same.
[Skip to 05 The clash](05-the-clash.md)

![Title card: operations. An operation is a small card. It says only what one person did.](pictures/04-deltas-and-arrival-0-title.svg)

The first ideas send the whole list. Now each phone sends only **what the person did**.

### 1. Every action is an operation <img src="../../assets/badges/deltas.svg" height="28" alt="Operations: send only the change">

![Ana adds milk. Ben adds eggs. Later, when milk is on his list too, Ben deletes milk. Each action makes one small card.](pictures/04-deltas-and-arrival-1-every-action.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Ana adds milk. Ben adds eggs. Later, when milk Ana#1 is on his list too, Ben deletes milk. Each action makes one small card.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Three cards: "+ milk Ana#1", "+ eggs Ben#1" and "delete milk Ben#2 (names Ana#1)". A delete goes out as a delete card, an envelope. Like every card, it has its own id, Ben#2: Ben's second card. It also names the card it removes, Ana#1.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If a person acts, then the phone writes one card with only that change. Add, delete and rename are all operations.

### 2. The id on every card <img src="../../assets/badges/deltas.svg" height="28" alt="Operations: send only the change">

![One card: "+ milk Ana#1". It holds the change, the name of the person, and a number.](pictures/04-deltas-and-arrival-2-the-id.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** One card: "+ milk Ana#1". It holds the change, the name of the person, and a number.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** The **id** is "Ana#1": Ana's first card. Her next card is Ana#2. Ben's delete card has its own id in the same way, Ben#2.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If a phone makes a card, then it gives the card a new id: the writer's name and the writer's next number. No two cards share an id. A delete card gets an id too.

### 3. Apply every card <img src="../../assets/badges/deltas.svg" height="28" alt="Operations: send only the change">

![Ana's card goes to Ben. Ben's card goes to Ana. Both phones now show bread, milk and eggs.](pictures/04-deltas-and-arrival-3-apply-every-card.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Ana's card goes to Ben. Ben's card goes to Ana. Both phones now show bread, milk and eggs.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Both phones hold the same two cards: "+ milk Ana#1" and "+ eggs Ben#1". Ben's delete card of frame 1 comes later: pages [05](05-the-clash.md) and [10](10-deletes.md) follow it. Frames 3 to 6 follow only the two add cards.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If a phone gets a card, then it applies the change. Same cards, same list.

Nothing is lost. Both of our wishes hold: the same list, and every change stays.

🔖 **The outbox and "got it".** Each phone keeps its cards in an outbox. It keeps its own cards there, and the cards it got.
If a phone gets a card, then it says "got it" to every phone it can reach.
If a phone has not said "got it" for a card yet, then the outbox sends the card to that phone.
If all the other phones have said "got it" for a card, then the card leaves the outbox.
If a phone has no signal, then it cannot send, and nothing reaches it. Its cards wait in the outbox.
The id tells a phone which card a "got it" is for. The tests below use these rules.

The official words: each card is an **operation**. Its id is a **unique tag**; papers call a pair like Ana#1 a **dot**. A "got it" is an **acknowledgement** (**ack**). The outbox and the acks make sure every card reaches every phone: **reliable broadcast**. [Part 1, chapter 03](../../1-the-idea/03-deltas-and-ids/README.md) teaches each word.


![Title card: arrival. Three tests: another order, another way, twice.](pictures/04-deltas-and-arrival-0-title-arrival.svg)

Cards travel in odd ways. Do the phones still agree? Three tests.

### 4. Test 1: another order <img src="../../assets/badges/deltas.svg" height="28" alt="Operations: send only the change">

![Ana's phone gets milk, then eggs. Ben's phone gets eggs, then milk. Both show bread, milk and eggs.](pictures/04-deltas-and-arrival-4-another-order.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Ana's phone gets milk, then eggs. Ben's phone gets eggs, then milk. Both show bread, milk and eggs.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Both phones hold the same two cards. Only the order they came in differs.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If two phones get the same cards in another order, then they show the same list.

### 5. Test 2: through Cara <img src="../../assets/badges/deltas.svg" height="28" alt="Operations: send only the change">

![Step 1: Ben has no signal. Ana's card reaches only Cara. Step 2: Ana loses her signal, and Ben gets one. Cara passes the card on to Ben. Ben shows bread, milk and eggs. Ben's "got it" reaches Cara, but not Ana.](pictures/04-deltas-and-arrival-5-through-cara.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Step 1: Ben is in a tunnel, with no signal. Ana's card reaches only Cara. Step 2: Ana loses her signal, and Ben gets one. Cara passes the card on to Ben. Ben shows bread, milk and eggs.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Ben holds "+ milk Ana#1". It is the same card, whatever way it came. Ben's phone says "got it". Cara gets it, so the card leaves Cara's outbox. Ana has no signal, so she does not get it. The card stays in Ana's outbox.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If a card comes by another way, then the phone shows the same list.

### 6. Test 3: the same card twice <img src="../../assets/badges/deltas.svg" height="28" alt="Operations: send only the change">

![Ana's signal comes back. Her outbox still holds + milk Ana#1, so it sends the card to Ben a second time. Ben's list still shows one milk. His "got it" reaches Ana now, and the card leaves her outbox.](pictures/04-deltas-and-arrival-6-twice.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Ana's signal comes back. She never got Ben's "got it" in test 2, so "+ milk Ana#1" is still in her outbox. It goes to Ben a second time. Ben's list still shows one milk.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** The first copy came through Cara. The second copy has the same id, Ana#1. Ben's phone has seen it already, so it ignores the copy. It says "got it" again. This time Ana's phone gets it, and the card leaves her outbox.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If a card comes twice, then the phone applies it once.


## The promise has a name

In all three tests, the phones end with the same list. This promise has a name: **convergence**.
Data built to keep this promise is a **CRDT**: a way to store data so phones can combine changes by themselves.
The letters stand for "Conflict-free Replicated Data Type" ([crdt.tech](https://crdt.tech/), read on the site's page).

Test 1 has a maths name: the operations are **commutative** (the order does not matter). Test 3 too: applying a card twice is the same as once, so it is **idempotent**. Here the id makes it so.

Data that sends operations like this is an **operation-based CRDT**. The other kind, a **state-based CRDT**, sends the whole list and merges it ([Part 1, chapter 02, page 02](../../1-the-idea/02-three-ways-to-share/02-newest-list-wins.md)).

Next: What happens when two operations clash?

---

[⬅️ Previous: 03 The first ideas](03-the-first-ideas.md) | [📖 Contents](README.md) | [Next ➡️ 05 The clash](05-the-clash.md)
