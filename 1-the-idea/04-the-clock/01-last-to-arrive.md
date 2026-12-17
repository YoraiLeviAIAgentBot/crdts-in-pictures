# 04.01 A broken version: last to arrive wins

[⬅️ Previous: Chapter 04: The clock](README.md) | [📖 Contents](README.md) | [Next ➡️ 02 A time stamp on each card](02-time-stamps.md)

Status: written

![Title card: a broken version, last to arrive wins. Each phone follows the last card it got.](pictures/01-last-to-arrive-0-title.svg)

On the last page of chapter 03, every phone showed bread, milk and eggs. Each phone held "+ milk Ana#1" and "+ eggs Ben#1".
Now two people change the same item, milk. Ana and Ben make their cards offline, so neither has seen the other's card. Two such changes to one item are a **clash**. In papers, the two changes are **concurrent**: neither writer had seen the other's change. The clash is a **conflict**. This book says clash.
This page tries the simplest rule: each phone follows the last card it got.

In this chapter, a phone reads each card about milk in one simple way: milk on the list, or milk off it. It does not look at which milk card a delete names. This is how many apps work. [Chapter 05](../05-same-is-not-right/README.md) shows what this throws away.

The list shows each name once. So Ana's second milk card does not add a second row. It says: we need milk again.

### 1. Who has what <img src="../../assets/badges/the-clash.svg" height="28" alt="The clash">

![Ana and Ben are offline. Ana needs more milk for a cake, so she adds milk again. Her screen still shows one milk. Ben buys the milk he sees and taps the trash can. Milk leaves his screen. Cara is at home, online, and makes no change.](pictures/01-last-to-arrive-1-who-has-what.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Ana and Ben are offline. Ana needs more milk for a cake, so she adds milk again. Her screen still shows one milk. Ben buys the milk he sees and taps the trash can. Milk leaves his screen. Cara is at home, online, and makes no change.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Ana's outbox holds "+ milk Ana#2". It is her second card, so it has a new id. Ben's outbox holds "delete milk Ben#2 (names Ana#1)". Its own id is Ben#2: his second card, after his eggs. It names only the milk Ben saw, Ana#1. Cara's outbox is empty.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If a phone has no signal, then its new card waits in its outbox.

No card carries a time yet. This page uses only the order in which the cards arrive.

### 2. The cards arrive, in a different order on each phone <img src="../../assets/badges/the-clash.svg" height="28" alt="The clash">

![Ben's phone gets a signal first. His delete card reaches Cara. Ana's phone is still offline, so it cannot get the card yet. Later Ana's phone comes back online. Her add card goes to Ben and to Cara, and Ben's delete card reaches Ana.](pictures/01-last-to-arrive-2-cards-arrive.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Ben's phone gets a signal first. His delete card reaches Cara. Ana's phone is still offline, so it cannot get the card yet. Later Ana's phone comes back online. Her add card goes to Ben and to Cara, and Ben's delete card reaches Ana.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Ana's phone got her own add card first, then Ben's delete card. Ben's phone got his own delete card first, then Ana's add card. Cara's phone got Ben's delete card first, then Ana's add card.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If a phone has no signal, then it cannot send, and nobody can send to it.

A phone applies its own card at once, when the person taps. So on each person's own phone, their own card always comes first.

### 3. Each phone follows the last card <img src="../../assets/badges/the-clash.svg" height="28" alt="The clash">

![Ana's phone got the delete card last, so it removes milk. Ben's phone got Ana's add card last, so milk comes back. Cara's phone got the delete card first and removed milk. Then Ana's add card came last, so milk comes back there too.](pictures/01-last-to-arrive-3-each-phone-decides.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Ana's phone got the delete card last, so it removes milk. Ben's phone got Ana's add card last, so milk comes back. Cara's phone got the delete card first and removed milk. Then Ana's add card came last, so milk comes back there too.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** All three phones hold the same two cards. Only the order they came in differs.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If the last card to arrive decides, then each phone decides by its own arrival order.

As said above, the phone reads each card only as "milk on" or "milk off".

### 4. Different lists <img src="../../assets/badges/the-clash.svg" height="28" alt="The clash">

![Ana's phone shows bread and eggs. Ben's and Cara's phones show bread, eggs and milk.](pictures/01-last-to-arrive-4-different-lists.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Ana's phone shows bread and eggs. Ben's and Cara's phones show bread, eggs and milk.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** The same two cards are on every phone. But the phones show different lists.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If arrival order decides, then each phone decides differently.

Ana and Ben each see the other person's wish. Ana wanted milk and lost it. Ben deleted milk and has it back.

This rule fails test 1 of [chapter 03](../03-deltas-and-ids/04-three-tests.md): the same cards in another order gave another list.

Check the three demands from [chapter 01](../01-what-goes-wrong/04-the-question.md):

- ❌ The same list on every phone: no.
- ❌ Nothing lost by accident: no. Ana's milk is gone from her own phone.
- ✅ Nobody in charge: yes.

Next: How can every phone pick the same card?

---

[⬅️ Previous: Chapter 04: The clock](README.md) | [📖 Contents](README.md) | [Next ➡️ 02 A time stamp on each card](02-time-stamps.md)
