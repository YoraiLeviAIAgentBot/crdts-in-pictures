# 02.02 Way 1: send the whole list

[⬅️ Previous: 01 The option tree](01-the-option-tree.md) | [📖 Contents](README.md) | [Next ➡️ 03 What a server is](03-what-a-server-is.md)

Status: written

![Title card: way 1, send the whole list. 1a: the newest list replaces the others. 1b: the lists are merged.](pictures/02-newest-list-wins-0-title.svg)

The first idea is the simplest. Each phone sends its whole list. Then a phone can do one of two things with the lists it gets.
In way 1a, the newest list replaces the others. In way 1b, the phone merges the lists. This page walks both.
We go on from chapter 01: Ana added milk, Ben added eggs, and the signal is back.

## Way 1a: newest whole list wins <img src="../../assets/badges/newest-whole-wins.svg" height="28" alt="Newest whole list wins">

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

## Way 1b: merge the whole lists <img src="../../assets/badges/merge-whole.svg" height="28" alt="Merge the whole lists">

Way 1a threw two lists away. A phone can also keep what is on all of them: it **merges** the lists.

### 5. Each phone merges the whole lists <img src="../../assets/badges/merge-whole.svg" height="28" alt="Merge the whole lists">

![The same three whole lists travel. Each phone keeps every item that is on any list. All three phones show bread, milk and eggs.](pictures/02-newest-list-wins-5-merge.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** The same three whole lists travel. Each phone keeps every item that is on any list. All three phones show bread, milk and eggs.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Each phone holds the same three whole lists as in frame 2: "bread, milk", "bread, eggs" and "bread". It merges them into one list: "bread, milk, eggs". No time is needed.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If whole lists meet, then the phone merges them. It keeps every item that is on any list.

So sending the whole list does not lose milk. Throwing a list away loses milk. Way 1b throws nothing away.

📦 Data that is shared this way is a **state-based CRDT** (its old name is CvRDT). The whole list is the **state**. The merge is also called a **join**. [Chapter 03, page 05](../03-deltas-and-ids/05-the-promise-has-a-name.md) explains the word CRDT.

A merge must end the same, however the lists meet. One case: Cara can merge Ana's list first, then Ben's. Or she can get Ben's list with Ana's already merged in. Both end the same. "The grouping does not matter" has a maths name: **associative**.

Two costs stay:

- A merge of lists keeps every add. To keep a delete too, each list must remember a deleted item as a hidden row. [Chapter 10, page 10](../../3-the-structures/10-set/10-deletes.md) shows hidden rows.
- The whole list travels every time, even for one new item. A **delta-state CRDT** sends only the part of the list that changed. The other phone merges that small part. In papers, that small part is a **delta**.

Check the three demands for way 1b:

- ✅ The same list on every phone: yes.
- ✅ Nothing lost by accident: yes. Milk and eggs both stay.
- ✅ Nobody in charge: yes.

Next: Can we stop the clash before it starts?

---

[⬅️ Previous: 01 The option tree](01-the-option-tree.md) | [📖 Contents](README.md) | [Next ➡️ 03 What a server is](03-what-a-server-is.md)
