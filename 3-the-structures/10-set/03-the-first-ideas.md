# 10.03 The first ideas

[⬅️ Previous: 02 All the options](02-all-the-options.md) | [📖 Contents](README.md) | [Next ➡️ 04 Operations and arrival](04-deltas-and-arrival.md)

Status: written

## Seen it? Skip <img src="../../assets/badges/seen-it-skip.svg" height="28" alt="Seen it? Skip">

Same as in every structure chapter: the newest whole list wins and loses milk; a lock blocks every offline edit.
[Skip to 05 The clash](05-the-clash.md)

![Title card: the first ideas. Send the whole list, or ask a server for a lock.](pictures/03-the-first-ideas-0-title.svg)

## Idea 1: the newest whole list wins <img src="../../assets/badges/newest-whole-wins.svg" height="28" alt="Newest whole list wins">

The first idea is simple. Each phone sends its whole list. The newest list replaces the other.
We go on from page 01: Ana added milk, Ben added eggs, and the signal is back.

### 1. Who has what <img src="../../assets/badges/newest-whole-wins.svg" height="28" alt="Newest whole list wins">

![Ana's phone shows bread and milk. Ben's phone shows bread and eggs.](pictures/03-the-first-ideas-1-who-has-what.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Ana's phone shows bread and milk. Ben's phone shows bread and eggs.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Each phone keeps its whole list, with the time it was saved. Ana saved at 6:00, Ben at 7:00.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If a phone saves its list, then it writes the time on it: a **time stamp**.

### 2. The whole lists travel <img src="../../assets/badges/newest-whole-wins.svg" height="28" alt="Newest whole list wins">

![Ana's phone sends her whole list to Ben. Ben's phone sends his whole list to Ana.](pictures/03-the-first-ideas-2-lists-travel.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Ana's phone sends her whole list to Ben. Ben's phone sends his whole list to Ana.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Two whole lists cross: "bread, milk" at 6:00 and "bread, eggs" at 7:00.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If a phone sends, then it sends the whole list, not only the change.

### 3. Each phone compares the times <img src="../../assets/badges/newest-whole-wins.svg" height="28" alt="Newest whole list wins">

![Each phone puts the two lists on a time line. 7:00 is later than 6:00.](pictures/03-the-first-ideas-3-compare-times.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Each phone puts the two lists on a time line. 7:00 is later than 6:00.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Each phone keeps Ben's list, from 7:00. It throws Ana's list away, from 6:00.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If two whole lists meet, then the later list stays. The other list is thrown away.

Ana's list goes as a whole. Her milk was only on her list, so the milk goes with it.

### 4. Milk is gone <img src="../../assets/badges/newest-whole-wins.svg" height="28" alt="Newest whole list wins">

![Both phones show bread and eggs. They match. But Ana's milk is gone, and nobody is told.](pictures/03-the-first-ideas-4-milk-is-gone.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Both phones show bread and eggs. They match. But Ana's milk is gone, and nobody is told.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Both phones hold the same list: bread, eggs, from 7:00.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If whole lists replace each other, then the phones agree, but a change can vanish.


So this idea gives one list on every phone. But it breaks our second wish: nobody's change should vanish.

The whole list is not the problem. Throwing a list away is. Way 1b merges the whole lists instead, so milk stays. [Part 1, chapter 02, page 02](../../1-the-idea/02-three-ways-to-share/02-newest-list-wins.md) shows it.

## Idea 2: a lock <img src="../../assets/badges/lock.svg" height="28" alt="A lock">

The second idea stops a clash before it starts. A phone must ask a **server** before it edits.
A server is one computer in the middle that every phone can reach.

### 1. Ana taps add milk <img src="../../assets/badges/lock.svg" height="28" alt="A lock">

![Ana is on a plane. She taps add milk. The button turns grey and spins.](pictures/03-the-first-ideas-5-ana-taps.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Ana is on a plane. She taps add milk. The button turns grey and spins.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Ana's phone holds one question: may I edit? It must send this question to the server first.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If a phone wants to edit, then it asks the server first and waits for a yes.

### 2. No answer comes back <img src="../../assets/badges/lock.svg" height="28" alt="A lock">

![The question leaves Ana's phone. It never reaches the server, because the plane has no signal.](pictures/03-the-first-ideas-6-no-answer.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** The question leaves Ana's phone. It never reaches the server, because the plane has no signal.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Ana's phone has asked. It has no answer. A lock needs a round trip: ask, then wait for the reply.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If no yes comes back, then the phone does not edit.

### 3. Offline is normal <img src="../../assets/badges/lock.svg" height="28" alt="A lock">

![Phones are often offline: on a plane, in a lift, or far away from the server.](pictures/03-the-first-ideas-7-offline-is-normal.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Phones are often offline: on a plane, in a lift, or far away from the server.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Each time, the phone waits. It cannot edit.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If a lock needs an answer, then nobody can edit offline.


A lock never clashes. But Ana cannot add milk on the plane. People edit on planes, in lifts and on a weak signal.
So the phones must edit first, and combine the changes later.

A server can also do more than a lock. It can number every change. Page [09 A server sets the order](09-a-server-sets-the-order.md) shows it.

Next: How can we send less than the whole thing?

---

[⬅️ Previous: 02 All the options](02-all-the-options.md) | [📖 Contents](README.md) | [Next ➡️ 04 Operations and arrival](04-deltas-and-arrival.md)
