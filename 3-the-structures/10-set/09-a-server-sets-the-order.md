# 10.09 A server sets the order

[⬅️ Previous: 08 When to use each](08-when-to-use-each.md) | [📖 Contents](README.md) | [Next ➡️ 10 Deletes and hidden rows](10-deletes.md)

Status: written

## Seen it? Skip <img src="../../assets/badges/seen-it-skip.svg" height="28" alt="Seen it? Skip">

Same as in every structure chapter: the server numbers the list edits, and every phone runs them in that order. An edit counts only when it reaches the server and gets its number.
[Skip to 11 In real apps](11-in-real-apps.md)

![Title card: a server sets the order. One computer in the middle numbers every change. Every phone follows the numbers.](pictures/09-a-server-sets-the-order-0-title.svg)

This is way 2b of the tree on page 02. There is no clash rule here. One computer in the middle, the **server**, puts the cards in a line. Every phone follows that line.
We take the same clash as on page 05: Ana adds milk again, Ben deletes milk, Cara adds jam.

### 1. Who has what <img src="../../assets/badges/server-order.svg" height="28" alt="A server sets the order">

![All three phones are offline. Ana's phone shows bread, milk and eggs. Ben's phone shows bread and eggs. Cara's phone shows bread, milk, eggs and jam.](pictures/09-a-server-sets-the-order-1-who-has-what.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** All three phones are offline. Ana's phone shows bread, milk and eggs. Ben's phone shows bread and eggs. Cara's phone shows bread, milk, eggs and jam.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Each phone holds one new card: Ana "+ milk Ana#2", Ben "delete milk Ben#2 (names Ana#1)", Cara "+ jam Cara#1". The cards wait in the outboxes.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If a phone is offline, then its card waits. With a server, the card goes to the server, not to the other phones.

### 2. The cards go to the server <img src="../../assets/badges/server-order.svg" height="28" alt="A server sets the order">

![The signal comes back. Every card goes to the server. Ben's card gets there first, then Ana's, then Cara's.](pictures/09-a-server-sets-the-order-2-to-the-server.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** The signal comes back. Every card goes to the server. Ben's card gets there first, then Ana's, then Cara's.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Ben's phone got its signal first, so his card arrives first. Ana's card was made earlier, at 6:00, but it arrives second.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If cards reach the server, then the server counts them in the order they arrive. The times on the cards do not decide.

### 3. The server numbers the cards <img src="../../assets/badges/server-order.svg" height="28" alt="A server sets the order">

![The server gives each card a number: 1 Ben's delete, 2 Ana's milk, 3 Cara's jam. It runs them on its one list. Below: what if Ana's card had come first.](pictures/09-a-server-sets-the-order-3-numbers.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** The server gives each card a number: 1 Ben's delete, 2 Ana's milk, 3 Cara's jam. It runs them on its one list.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Card 1 takes milk off the list. Card 2 puts milk back on. Card 3 adds jam.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If the server runs a card, then it runs it on the list as the list is at that moment. It does not read the ids.

What if Ana's card had come first? Then the add runs first and the delete runs last. Milk would end gone.
The order of arrival decides, not a clash rule.

### 4. Every phone follows <img src="../../assets/badges/server-order.svg" height="28" alt="A server sets the order">

![Every phone shows bread, eggs, jam and milk. Milk stays, because Ana's card came after Ben's.](pictures/09-a-server-sets-the-order-4-every-phone-follows.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Every phone shows bread, eggs, jam and milk. Milk stays, because Ana's card came after Ben's.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** The server sends the numbered cards to every phone: #1 delete milk Ben#2, #2 + milk Ana#2, #3 + jam Cara#1.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If every phone runs the same cards in the same numbered order, then every phone shows the same list.

### 5. What it costs <img src="../../assets/badges/server-order.svg" height="28" alt="A server sets the order">

![Days later, Ana is on a plane. She adds tea at 10:00. Her tea row is pale and marked waiting. Ben's phone does not show tea yet.](pictures/09-a-server-sets-the-order-5-the-cost.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Days later, Ana is on a plane. She adds tea at 10:00. Her tea row is pale and marked waiting. Ben's phone does not show tea yet.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Ana's card "+ tea Ana#6" waits in her outbox. It is her sixth card: it comes after her cards of page 08. It has no number from the server yet.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If a card has no number yet, then it does not count. A card gets its number only when the phone has a signal.

A server keeps things simple: one line, one order, no clash rule. The price is the signal. Offline, an edit waits.
When the numbers come in, a screen can jump. Ben deleted milk and saw it go. After card 2, milk is back on his screen.

Next: Do deletes cause trouble here?

---

[⬅️ Previous: 08 When to use each](08-when-to-use-each.md) | [📖 Contents](README.md) | [Next ➡️ 10 Deletes and hidden rows](10-deletes.md)
