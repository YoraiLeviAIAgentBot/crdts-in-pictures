# 03.03 Apply every card

[⬅️ Previous: 02 The id on every card](02-the-id.md) | [📖 Contents](README.md) | [Next ➡️ 04 Three tests: another order, through Cara, the same card twice](04-three-tests.md)

Status: written

![Title card: apply every card. Each phone applies every card it gets.](pictures/03-apply-every-card-0-title.svg)

We go back to the story of chapter 01. Ana added milk on the plane. Ben added eggs in the tunnel. Now they send operations.

### 1. Who has what <img src="../../assets/badges/deltas.svg" height="28" alt="Operations: send only the change">

![The signal is back. Ana's outbox holds + milk Ana#1. Ben's outbox holds + eggs Ben#1. Cara's outbox is empty.](pictures/03-apply-every-card-1-who-has-what.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** The signal is back. Ana's phone shows bread and milk. Ben's phone shows bread and eggs. Cara's phone shows bread.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Ana's outbox holds "+ milk Ana#1". Ben's outbox holds "+ eggs Ben#1". Cara's outbox is empty.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If the signal comes back, then each phone sends the cards in its outbox to the other phones.

### 2. The cards travel <img src="../../assets/badges/deltas.svg" height="28" alt="Operations: send only the change">

![Ana gets + eggs Ben#1 and adds eggs. Ben gets + milk Ana#1 and adds milk. Cara gets both cards and adds both.](pictures/03-apply-every-card-2-cards-travel.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Ana gets "+ eggs Ben#1" and adds eggs. Ben gets "+ milk Ana#1" and adds milk. Cara gets both cards and adds both.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Each phone gets only the cards it did not have yet. Nobody sends a whole list.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If a phone gets a card, then it applies it: it does what the card says. Then it says "got it" to every phone it can reach.

🔖 A phone keeps every card it holds in its outbox: its own cards and the cards it got.
If a phone has not said "got it" for a card yet, then the outbox sends the card to that phone.
The phone that made a card has it already. If all the other phones have said "got it" for a card, then the card leaves the outbox.
Every card has its own id, also a delete card. The id tells a phone which card a "got it" is for.
If a phone has no signal, then it cannot send. Its cards wait in the outbox.
A "got it" is an **acknowledgement**, or **ack** for short. The outbox and the acks together make sure that every card reaches every phone in the end. In papers this is called **reliable broadcast**.

On this page every signal is good, so every "got it" arrives at once. No card goes out twice.
[Page 04](04-three-tests.md) shows what happens if a card or a "got it" is lost.

### 3. The same list everywhere <img src="../../assets/badges/deltas.svg" height="28" alt="Operations: send only the change">

![All three phones show bread, milk and eggs. They hold the same two cards.](pictures/03-apply-every-card-3-the-end.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** All three phones show bread, milk and eggs.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Every phone holds the same two cards: "+ milk Ana#1" and "+ eggs Ben#1".

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If a phone holds the same cards as another, then it shows the same list.

Check the three demands from [chapter 01](../01-what-goes-wrong/04-the-question.md):

- ✅ The same list on every phone: yes.
- ✅ Nothing lost by accident: yes. Milk and eggs both stay.
- ✅ Nobody in charge: yes. Ana and Ben edited offline, and no one said yes first.

Next: Does it still work if the cards arrive in odd ways?

---

[⬅️ Previous: 02 The id on every card](02-the-id.md) | [📖 Contents](README.md) | [Next ➡️ 04 Three tests: another order, through Cara, the same card twice](04-three-tests.md)
