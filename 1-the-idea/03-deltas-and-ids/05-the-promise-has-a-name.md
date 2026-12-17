# 03.05 The promise has a name

[⬅️ Previous: 04 Three tests: another order, through Cara, the same card twice](04-three-tests.md) | [📖 Contents](README.md) | [Next ➡️ 03b Send the whole list, and merge](../03b-send-the-whole-state/00-core.md)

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

This book's way 3 is an **operation-based CRDT** (also called a CmRDT): the phones send operations, and each phone applies every operation once. Way 1b of [chapter 02](../02-three-ways-to-share/02-newest-list-wins.md) is the other kind, a **state-based CRDT** (also called a CvRDT): the phones send their whole state and merge it. Its small form, which sends only the changed part of the state, is a **delta-state CRDT**.

The promise in full has a name too: **strong eventual consistency**. It says two things. Every card reaches every phone in the end. And phones that got the same cards show the same list.

So far each card hit a different item. Milk and eggs never got in each other's way.
Way 1b, where phones send the whole list, still needs its own story. The next page tells it, and shows where a delete goes wrong.

Next: How do phones merge whole lists, and what goes wrong with a delete?

---

[⬅️ Previous: 04 Three tests: another order, through Cara, the same card twice](04-three-tests.md) | [📖 Contents](README.md) | [Next ➡️ 03b Send the whole list, and merge](../03b-send-the-whole-state/00-core.md)
