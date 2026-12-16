# 02.05 Way 2b: a server sets the order

[⬅️ Previous: 04 Way 2a: a lock](04-a-lock.md) | [📖 Contents](README.md) | [Next ➡️ 06 Why offline wins](06-why-offline-wins.md)

Status: written

![Title card: way 2b, a server sets the order. The server numbers every change. Every phone follows.](pictures/05-a-server-sets-the-order-0-title.svg)

This idea keeps the server, but drops the lock. Every phone edits at once, even offline.
Later the server puts all the changes in one order. Every phone follows that order.

### 1. Ben's change arrives first <img src="../../assets/badges/server-order.svg" height="28" alt="A server sets the order">

![Ben leaves the tunnel first. His change, add eggs, goes up to the server. The server gives it number 1. Ana is still on the plane.](pictures/05-a-server-sets-the-order-1-ben-first.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Ben leaves the tunnel first. His change, add eggs, goes up to the server. The server gives it number 1. Ana is still on the plane.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** The server holds "#1 + eggs". Ana's outbox still holds "+ milk". It has no number yet.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If a change reaches the server, then the server gives it the next number.

### 2. Ana's change arrives second <img src="../../assets/badges/server-order.svg" height="28" alt="A server sets the order">

![Ana lands. Her change, add milk, reaches the server second. The server gives it number 2.](pictures/05-a-server-sets-the-order-2-ana-second.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Ana lands. Her change, add milk, reaches the server second. The server gives it number 2.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** The server holds "#1 + eggs" and "#2 + milk".

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If changes reach the server one after another, then their numbers follow the order they arrived in. The phone clocks do not count.

### 3. Every phone follows the numbers <img src="../../assets/badges/server-order.svg" height="28" alt="A server sets the order">

![The server sends both changes, with their numbers, to every phone. Each phone applies 1, then 2. All three phones show bread, eggs and milk.](pictures/05-a-server-sets-the-order-3-every-phone-follows.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** The server sends both changes, with their numbers, to every phone. Each phone applies 1, then 2. All three phones show bread, eggs and milk.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Every phone holds the same two numbered changes: "#1 + eggs" and "#2 + milk".

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If the server numbered the changes, then every phone follows its numbers.

Here the order hardly matters, because milk and eggs are different items. It matters when two changes hit the same item. Then the change with the higher number comes last, so it stays.

Check the three demands from [chapter 01](../01-what-goes-wrong/04-the-question.md):

- ✅ The same list on every phone: yes, once every change has its number.
- ✅ Nothing lost by accident: yes, here. Both milk and eggs stay.
- ❌ Nobody in charge: no. The server is in charge. Until Ana landed, her milk had no number, and nobody else could see it.

Do not mix this way up with **operational transformation** (OT), which Google Docs uses. With OT, the server also rewrites an edit so that it still fits after the edits before it. Here, the server only numbers the changes.

It needs a connection to settle. The structure chapters walk this way on each kind of data. For the shopping list, see [chapter 10 Set, page 09](../../3-the-structures/10-set/09-a-server-sets-the-order.md).

Next: Can phones settle it with no one in the middle?

---

[⬅️ Previous: 04 Way 2a: a lock](04-a-lock.md) | [📖 Contents](README.md) | [Next ➡️ 06 Why offline wins](06-why-offline-wins.md)
