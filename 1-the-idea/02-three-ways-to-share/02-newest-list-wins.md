# 02.02 Way 1: newest whole list wins

[⬅️ Previous: 01 The option tree](01-the-option-tree.md) | [📖 Contents](README.md) | [Next ➡️ 03 What a server is](03-what-a-server-is.md)

Status: written

![Title card: way 1, newest whole list wins. Each phone sends its whole list. The newest one stays.](pictures/02-newest-list-wins-0-title.svg)

The first idea is the simplest. Each phone sends its whole list. The newest list replaces the others.
We go on from chapter 01: Ana added milk, Ben added eggs, and the signal is back.

### 1. Who has what <img src="../../assets/badges/newest-whole-wins.svg" height="28" alt="Newest whole list wins">

![Ana's phone shows bread and milk, saved at 6:00. Ben's phone shows bread and eggs, saved at 7:00. Cara's phone shows bread, saved at 5:00.](pictures/02-newest-list-wins-1-who-has-what.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Ana's phone shows bread and milk, saved at 6:00. Ben's phone shows bread and eggs, saved at 7:00. Cara's phone shows bread, saved at 5:00.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Each phone keeps its whole list, with the time it was saved. That time is a **time stamp** 🕓.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If a phone saves its list, then it writes the time on the whole list.

### 2. The whole lists travel <img src="../../assets/badges/newest-whole-wins.svg" height="28" alt="Newest whole list wins">

![Each phone sends its whole list, with its time, to the other two phones.](pictures/02-newest-list-wins-2-lists-travel.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Each phone sends its whole list, with its time, to the other two phones.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Now every phone holds three whole lists. They are "bread, milk" at 6:00, "bread, eggs" at 7:00, and "bread" at 5:00.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If a phone sends, then it sends the whole list, not only the change.

### 3. Each phone compares the times <img src="../../assets/badges/newest-whole-wins.svg" height="28" alt="Newest whole list wins">

![Each phone puts the three times on a time line. 7:00 is the latest, so Ben's list stays. Cara's and Ana's lists are thrown away.](pictures/02-newest-list-wins-3-compare-times.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Each phone puts the three times on a time line. 7:00 is the latest, so Ben's list stays. Cara's and Ana's lists are thrown away.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Each phone keeps Ben's list, from 7:00. It throws away the lists from 5:00 and 6:00.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If whole lists meet, then the list with the latest time stays. The others are thrown away.

Every phone sees the same three times. So every phone makes the same choice, with no talk between them.

### 4. Milk is gone <img src="../../assets/badges/newest-whole-wins.svg" height="28" alt="Newest whole list wins">

![All three phones show bread and eggs. They match. But Ana's milk is gone, and nobody is told.](pictures/02-newest-list-wins-4-milk-is-gone.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** All three phones show bread and eggs. They match. But Ana's milk is gone, and nobody is told.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** All three phones hold the same list: bread, eggs, from 7:00.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If whole lists replace each other, then the phones agree, but a change can vanish.

Check the three demands from [chapter 01](../01-what-goes-wrong/04-the-question.md):

- ✅ The same list on every phone: yes.
- ❌ Nothing lost by accident: no. Ana's milk is gone. Ana did not delete it.
- ✅ Nobody in charge: yes. The phones decide by themselves.

The structure chapters walk this idea on each kind of data. For the shopping list, see [chapter 10 Set, page 03](../../3-the-structures/10-set/03-the-first-ideas.md).

Next: Can we stop the clash before it starts?

---

[⬅️ Previous: 01 The option tree](01-the-option-tree.md) | [📖 Contents](README.md) | [Next ➡️ 03 What a server is](03-what-a-server-is.md)
