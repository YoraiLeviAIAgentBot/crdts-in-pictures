# 10.02 All the options

[⬅️ Previous: 01 The setup](01-the-setup.md) | [📖 Contents](README.md) | [Next ➡️ 03 The first ideas](03-the-first-ideas.md)

Status: written

![Title card: all the options. Every way a team could solve it, as one tree.](pictures/02-all-the-options-0-title.svg)

A team that builds the shopping list app must pick a way to share edits.
This page shows every option at once. The next pages walk through each one, step by step.

## The tree <img src="../../assets/badges/all-the-options.svg" height="28" alt="All the options">

![The tree of every option: newest whole list wins; ask the server, with a lock or a server that sets the order; deltas, with four tie rules](pictures/02-all-the-options-1-the-tree.svg)

There are three ways to share an edit:

1. **Newest whole list wins.** Each phone sends its whole list. The list with the later time replaces the other.
2. **Ask the server.** One computer in the middle, the **server**, settles it. It can do this in two ways.
   - **2a A lock.** A phone asks the server first. It edits only after a yes.
   - **2b A server sets the order.** The server numbers every change. Every phone applies the changes in that order.
3. **Deltas.** Each phone sends only its change, as a small card. A **delta** is only the change.

Deltas need one more choice. Sometimes two deltas clash on one item. Then a **tie rule** decides.
For a set there are four tie rules:

- **Add wins.** If an add and a delete clash, then the add stays.
- **Remove wins.** If an add and a delete clash, then the delete wins.
- **Last writer wins.** If two changes hit one item, then the change with the later time stays.
- **Only grows.** Nobody can delete, so nothing can clash.

## Each option, and its effect on the list

The three ways, each with a tiny picture of what it does to our list:

![Four tiles: newest whole list wins loses milk; a lock waits offline; a server numbers the changes; deltas send only the change](pictures/02-all-the-options-2-three-ways.svg)

The four tie rules under deltas, each on the same small clash. Ben deletes milk while Ana adds milk:

![Four tiles: add wins keeps milk; remove wins loses milk; last writer wins keeps the later change; only grows has no delete button](pictures/02-all-the-options-3-tie-rules.svg)

Each tile is one line here. Pages 03 to 06 walk through each one, frame by frame.

Next: What does each option do, step by step? We start with the first ideas: the newest whole list, and a lock.

---

[⬅️ Previous: 01 The setup](01-the-setup.md) | [📖 Contents](README.md) | [Next ➡️ 03 The first ideas](03-the-first-ideas.md)
