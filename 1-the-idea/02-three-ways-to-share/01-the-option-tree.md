# 02.01 The option tree

[⬅️ Previous: Chapter 02: Three ways to share an edit](README.md) | [📖 Contents](README.md) | [Next ➡️ 02 Way 1: newest whole list wins](02-newest-list-wins.md)

Status: written

![Title card: the option tree. Every way to share an edit, before any detail.](pictures/01-the-option-tree-0-title.svg)

A team builds the shopping list app. It must pick a way to share edits.
This page shows every way at once, as a menu. The next pages walk through each one.

## The tree <img src="../../assets/badges/all-the-options.svg" height="28" alt="All the options">

![The tree of every option: 1 newest whole list wins; 2 ask the server, with 2a a lock or 2b a server that sets the order; 3 deltas, then a tie rule.](pictures/01-the-option-tree-1-the-tree.svg)

There are three ways to share an edit. This book numbers them the same way everywhere.

1. <img src="../../assets/badges/newest-whole-wins.svg" height="24" alt="Newest whole list wins"> **Newest whole list wins.** Each phone sends its whole list. The list with the latest time replaces the others.
2. **Ask the server.** A **server** is one computer in the middle. It settles the edits, in one of two ways:
   - **2a** <img src="../../assets/badges/lock.svg" height="24" alt="A lock"> **A lock.** A phone asks the server first. It edits only after a yes.
   - **2b** <img src="../../assets/badges/server-order.svg" height="24" alt="A server sets the order"> **A server sets the order.** The server numbers every change. Every phone applies the changes in that order.
3. <img src="../../assets/badges/deltas.svg" height="24" alt="Deltas: send only the change"> **Deltas.** Each phone sends only its change, as a small card. A **delta** is only the change.

Deltas need one more choice. Sometimes two deltas hit the same item. Then a **tie rule** decides.
Each kind of data has its own tie rules. Part 3 shows them, for example for the shopping list in [chapter 10 Set](../../3-the-structures/10-set/02-all-the-options.md).

## Each way, and its effect on the list

![Four tiles: newest whole list wins loses milk; a lock waits offline; a server numbers the changes; deltas send only the change.](pictures/01-the-option-tree-2-the-effects.svg)

- **1 Newest whole list wins:** the later list replaces the other. Milk is lost. Page 02 walks it.
- **2a A lock:** no answer from the server, so no edit offline. Page 04 walks it.
- **2b A server sets the order:** the server numbers the changes. It needs a signal. Page 05 walks it.
- **3 Deltas:** only the changes travel. Nothing is replaced. Chapter 03 walks it.

Next: What happens with way 1?

---

[⬅️ Previous: Chapter 02: Three ways to share an edit](README.md) | [📖 Contents](README.md) | [Next ➡️ 02 Way 1: newest whole list wins](02-newest-list-wins.md)
