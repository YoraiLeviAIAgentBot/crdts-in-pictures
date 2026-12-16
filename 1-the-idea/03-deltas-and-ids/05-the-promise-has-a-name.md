# 03.05 The promise has a name

[⬅️ Previous: 04 Three tests: another order, through Cara, the same card twice](04-three-tests.md) | [📖 Contents](README.md) | [Next ➡️ Chapter 04: The clock](../04-the-clock/README.md)

Status: written

![Title card: the promise has a name. Same cards, same list, on every phone.](pictures/05-the-promise-has-a-name-0-title.svg)

In every test, the phones ended with the same list. Order, detour and copies did not change it.

## Same cards, same list <img src="../../assets/badges/same-on-all.svg" height="28" alt="Same on all phones">

![Three phones hold the same two cards and show the same list: bread, milk and eggs. This promise is called convergence.](pictures/05-the-promise-has-a-name-1-convergence.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Ana, Ben and Cara each show bread, milk and eggs.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Each phone holds the same two cards: "+ milk Ana#1" and "+ eggs Ben#1".

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If phones hold the same cards, then they show the same list, in any order and by any way.

🤝 This promise has a name: **convergence**. The copies come together on one list.

📦 Data built to keep this promise is a **CRDT**: a way to store data so phones can combine changes by themselves.
The letters stand for "Conflict-free Replicated Data Type" ([crdt.tech](https://crdt.tech/), read on the site's page). The same page says each copy may be changed on its own, and the copies can always be merged.

<sub>Small print: the maths names of the three tests are commutative (test 1, another order), associative (test 2, another way) and idempotent (test 3, twice).</sub>

So far each card hit a different item. Milk and eggs never got in each other's way.
But what if Ana adds milk while Ben deletes the same milk? [Chapter 04](../04-the-clock/README.md) starts there.

Next: Two cards about the same milk, which one counts?

---

[⬅️ Previous: 04 Three tests: another order, through Cara, the same card twice](04-three-tests.md) | [📖 Contents](README.md) | [Next ➡️ Chapter 04: The clock](../04-the-clock/README.md)
