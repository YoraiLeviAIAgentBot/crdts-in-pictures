# 03.02 The id on every card

[⬅️ Previous: 01 Every action is an operation](01-every-action-is-a-delta.md) | [📖 Contents](README.md) | [Next ➡️ 03 Apply every card](03-apply-every-card.md)

Status: written

![Title card: the id on every card. Who made the card, and its number.](pictures/02-the-id-0-title.svg)

Two cards can say the same thing: "+ milk". The phone must still tell them apart. So every card carries an id: an add card, a change card and a delete card.

## Who and number <img src="../../assets/badges/deltas.svg" height="28" alt="Operations: send only the change">

![One card: + milk Ana#1. Arrows point to the change, add milk; to who, Ana; and to the number, 1, her first card. Below, each person counts their own cards: Ana#1, Ana#2, Ana#3; Ben#1, Ben#2; Cara#1. At the bottom, a delete card: delete milk Ben#2 (names Ana#1). One arrow points to its own id, Ben#2. One arrow points to the card it removes, Ana#1.](pictures/02-the-id-1-who-and-number.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** One card: "+ milk Ana#1". Arrows point to the change, to who made it, and to her number. Below, each person counts their own cards. At the bottom is Ben's delete card from page 01, with two arrows: one to its own id, one to the card it removes.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** The **id** is "Ana#1": Ana's first card. Her next card is Ana#2. Ben's first card is Ben#1. His delete card is his second card, so its id is Ben#2. Its words "names Ana#1" say which card it removes.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If a phone makes a card, then it gives the card a new id. The id is the writer's name and the writer's next number.

🔖 Each person counts only their own cards. So Ana and Ben never need to talk to pick a number.

The id is a **unique tag**: no other card has it. In papers, a pair like Ana#1 (a writer and a number) is called a **dot**.
No two cards share an id. If Ana adds milk a second time, that card is Ana#2, not Ana#1.
This holds for every kind of card. A delete card has its own id too, and it also names the id of the card it removes, as on [page 01](01-every-action-is-a-delta.md).
So every card carries the name of the person who wrote it: the **writer**. The card keeps that name, whatever way it travels.

In real apps, the writer's name is a long code for one phone or one app, not a first name. Papers call it the **replica ID**. Automerge calls it the actor ID, and Yjs calls it the clientID (second-hand, from their documentation).

Next: What does a phone do with the cards it gets?

---

[⬅️ Previous: 01 Every action is an operation](01-every-action-is-a-delta.md) | [📖 Contents](README.md) | [Next ➡️ 03 Apply every card](03-apply-every-card.md)
