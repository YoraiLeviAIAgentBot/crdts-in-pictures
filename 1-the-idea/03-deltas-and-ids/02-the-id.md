# 03.02 The id on each add or change card

[⬅️ Previous: 01 Every action is a delta](01-every-action-is-a-delta.md) | [📖 Contents](README.md) | [Next ➡️ 03 Apply every card](03-apply-every-card.md)

Status: written

![Title card: the id on each add or change card. Who made the card, and its number.](pictures/02-the-id-0-title.svg)

Two cards can say the same thing: "+ milk". The phone must still tell them apart. So every card that adds or changes an item carries an id.

## Who and number <img src="../../assets/badges/deltas.svg" height="28" alt="Deltas: send only the change">

![One card: + milk Ana#1. Arrows point to the change, add milk; to who, Ana; and to the number, 1, her first card. Below, each person counts their own cards: Ana#1, Ana#2, Ana#3; Ben#1, Ben#2; Cara#1.](pictures/02-the-id-1-who-and-number.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** One card: "+ milk Ana#1". Arrows point to the change, to who made it, and to her number. Below, each person counts their own cards.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** The **id** is "Ana#1": Ana's first card. Her next card is Ana#2. Ben's first card is Ben#1.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If a phone makes a card that adds or changes an item, then it gives the card a new id. The id is the person's name and the next number.

🔖 Each person counts only their own cards. So Ana and Ben never need to talk to pick a number.
No two cards share an id. If Ana adds milk a second time, that card is Ana#2, not Ana#1.
A delete card is different. It has no id of its own. It names the id of the card it removes, as on [page 01](01-every-action-is-a-delta.md).

Next: What does a phone do with the cards it gets?

---

[⬅️ Previous: 01 Every action is a delta](01-every-action-is-a-delta.md) | [📖 Contents](README.md) | [Next ➡️ 03 Apply every card](03-apply-every-card.md)
