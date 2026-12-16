# 10.02 All the options

[⬅️ Previous: 01 The setup](01-the-setup.md) | [📖 Contents](README.md) | [Next ➡️ 03 The first ideas](03-the-first-ideas.md)

Status: written

![Title card: all the options. Every way a team could solve it, as one tree.](pictures/02-all-the-options-0-title.svg)

A team that builds the shopping list app must pick a way to share edits.
This page shows every option at once. The next pages walk through each one, step by step.

## The tree <img src="../../assets/badges/all-the-options.svg" height="28" alt="All the options">

![The tree of every option: send the whole list, with newest whole list wins or merge the whole lists; ask the server, with a lock or a server that sets the order; operations, with three clash rules, and a set that only grows, with no clash](pictures/02-all-the-options-1-the-tree.svg)

There are three ways to share an edit:

1. **Send the whole list.** Each phone sends its whole list. Then the phones do one of two things:
   - **1a Newest whole list wins.** The list with the later time replaces the other.
   - **1b Merge the whole lists.** Each phone keeps every item that is on any list. [Part 1, chapter 02, page 02](../../1-the-idea/02-three-ways-to-share/02-newest-list-wins.md) shows it. This chapter follows way 3.
2. **Ask the server.** One computer in the middle, the **server**, settles it. It can do this in two ways.
   - **2a A lock.** A phone asks the server first. It edits only after a yes.
   - **2b A server sets the order.** The server numbers every change. Every phone applies the changes in that order.
3. **Operations.** Each phone sends only its change, as a small card. Each card is an **operation**: one change, sent as a message.

Operations need one more choice. Sometimes two operations clash on one item. Then a **clash rule** decides. Papers call it a **conflict resolution rule**. It is not a tie-break: a tie-break only orders two cards with the same count.
For a set there are three clash rules:

- **Add wins.** If an add and a delete clash, then the add stays.
- **Remove wins.** If an add and a delete clash, then the delete wins.
- **Last writer wins.** If two changes hit one item, then the change with the later time stays.

A set can also have no clash at all:

- **Only grows.** Nobody can delete, so nothing can clash. No clash rule is needed. This set is a **grow-only set**, or **G-Set**.

## Each option, and its effect on the list

The three ways, each with a tiny picture of what it does to our list:

![Five tiles: newest whole list wins loses milk; merging the whole lists keeps milk and eggs; a lock waits offline; a server numbers the changes; operations send only the change](pictures/02-all-the-options-2-three-ways.svg)

The three clash rules under operations, each on the same small clash. Ben deletes milk while Ana adds milk. The fourth tile is the set that only grows: it has no clash.

![Four tiles: add wins keeps milk; remove wins loses milk; last writer wins keeps the later change; only grows has no delete button, so it has no clash](pictures/02-all-the-options-3-clash-rules.svg)

Each tile is one line here. Pages 03 to 06 walk through each one, frame by frame.

Next: What does each option do, step by step? We start with the first ideas: the newest whole list, and a lock.

---

[⬅️ Previous: 01 The setup](01-the-setup.md) | [📖 Contents](README.md) | [Next ➡️ 03 The first ideas](03-the-first-ideas.md)
