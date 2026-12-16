# 02.01 The option tree

[⬅️ Previous: Chapter 02: Three ways to share an edit](README.md) | [📖 Contents](README.md) | [Next ➡️ 02 Way 1: send the whole list](02-newest-list-wins.md)

Status: written

![Title card: the option tree. Every way to share an edit, before any detail.](pictures/01-the-option-tree-0-title.svg)

A team builds the shopping list app. It must pick a way to share edits.
This page shows every way at once, as a menu. The next pages walk through each one.

## The tree <img src="../../assets/badges/all-the-options.svg" height="28" alt="All the options">

![The tree of every option: 1 send the whole list, with 1a newest whole list wins or 1b merge the whole lists; 2 ask the server, with 2a a lock or 2b a server that sets the order; 3 operations, then a clash rule.](pictures/01-the-option-tree-1-the-tree.svg)

There are three ways to share an edit. This book numbers them the same way everywhere.

1. **Send the whole list.** Each phone sends its whole list. Then the phones do one of two things:
   - **1a** <img src="../../assets/badges/newest-whole-wins.svg" height="24" alt="Newest whole list wins"> **Newest whole list wins.** The list with the latest time replaces the others.
   - **1b** <img src="../../assets/badges/merge-whole.svg" height="24" alt="Merge the whole lists"> **Merge the whole lists.** Each phone keeps every item that is on any list.
2. **Ask the server.** A **server** is one computer in the middle. It settles the edits, in one of two ways:
   - **2a** <img src="../../assets/badges/lock.svg" height="24" alt="A lock"> **A lock.** A phone asks the server first. It edits only after a yes.
   - **2b** <img src="../../assets/badges/server-order.svg" height="24" alt="A server sets the order"> **A server sets the order.** The server numbers every change. Every phone applies the changes in that order.
3. <img src="../../assets/badges/deltas.svg" height="24" alt="Operations: send only the change"> **Operations.** Each phone sends only its change, as a small card. Each card is an **operation**: one change, sent as a message.

Operations need one more choice. Sometimes two operations hit the same item. Then a **clash rule** decides.
Each kind of data has its own clash rules. Part 3 shows them, for example for the shopping list in [chapter 10 Set](../../3-the-structures/10-set/02-all-the-options.md).

## Each way, and its effect on the list

![Five tiles: newest whole list wins loses milk; merging the whole lists keeps milk and eggs; a lock waits offline; a server numbers the changes; operations send only the change.](pictures/01-the-option-tree-2-the-effects.svg)

- **1a Newest whole list wins:** the later list replaces the other. Milk is lost. Page 02 walks it.
- **1b Merge the whole lists:** nothing is replaced, so milk and eggs both stay. Page 02 shows it too.
- **2a A lock:** no answer from the server, so no edit offline. Page 04 walks it.
- **2b A server sets the order:** the server numbers the changes. It needs a signal. Page 05 walks it.
- **3 Operations:** only the changes travel. Nothing is replaced. Chapter 03 walks it.

Next: What happens with way 1?

---

[⬅️ Previous: Chapter 02: Three ways to share an edit](README.md) | [📖 Contents](README.md) | [Next ➡️ 02 Way 1: send the whole list](02-newest-list-wins.md)
