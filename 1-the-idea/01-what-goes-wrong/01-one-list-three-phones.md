# 01.01 One list, three phones

[⬅️ Previous: Chapter 01: What goes wrong without CRDTs](README.md) | [📖 Contents](README.md) | [Next ➡️ 02 Offline is normal](02-offline-is-normal.md)

Status: written

![Title card: one list, three phones. Ana, Ben and Cara share one shopping list.](pictures/01-one-list-three-phones-0-title.svg)

👋 Meet the three people of this book: Ana, Ben and Cara. They share one shopping list on their phones.
Today the list holds one thing: bread.

### 1. Three phones, three copies <img src="../../assets/badges/the-setup.svg" height="28" alt="The setup">

![Ana, Ben and Cara each have the list on their phone. It shows bread. All three phones are connected.](pictures/01-one-list-three-phones-1-three-copies.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Ana, Ben and Cara each have the list on their phone. It shows bread. All three phones are connected.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Each phone keeps its own **copy** of the list: bread. There is no single list somewhere else. There are three copies, one on each phone.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If one phone changes its copy, then the other copies should show that change too.

While all three phones are connected, this is easy. A change goes out at once, and the others show it a moment later.

Next: What if a phone loses contact?

---

[⬅️ Previous: Chapter 01: What goes wrong without CRDTs](README.md) | [📖 Contents](README.md) | [Next ➡️ 02 Offline is normal](02-offline-is-normal.md)
