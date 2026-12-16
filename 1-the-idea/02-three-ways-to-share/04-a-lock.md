# 02.04 Way 2a: a lock

[⬅️ Previous: 03 What a server is](03-what-a-server-is.md) | [📖 Contents](README.md) | [Next ➡️ 05 Way 2b: a server sets the order](05-a-server-sets-the-order.md)

Status: written

![Title card: way 2a, a lock. Ask the server first. Edit only after a yes.](pictures/04-a-lock-0-title.svg)

The second idea stops a clash before it starts. A phone must ask the server before it edits.
Only one phone at a time gets a yes. So two edits can never clash.

This page starts the story again, this time with a lock. The milk and eggs of chapter 01 are not there yet. The list holds only bread.
Ana is on a plane. Ben has just left the tunnel, so he has a signal. Cara is at home.
Each of them wants to add one thing: Ana wants milk, Ben wants eggs, and Cara wants jam, because her jam is used up.

### 1. Ana taps add milk <img src="../../assets/badges/lock.svg" height="28" alt="A lock">

![A fresh start with a lock: all phones show bread. Ana, on a plane, taps add milk, and the button spins. Ben wants eggs, Cara wants jam.](pictures/04-a-lock-1-ana-taps.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** A fresh start, with a lock. All phones show bread. Ana is on a plane. She taps add milk. The button turns grey and spins.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Ana's phone holds one question: may I edit? It must send this question to the server first. Ben's and Cara's phones hold nothing new yet.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If a phone wants to edit, then it asks the server first and waits for a yes.

### 2. Two phones ask at once <img src="../../assets/badges/lock.svg" height="28" alt="A lock">

![Ana's question never reaches the server, because the plane has no signal. Ben and Cara ask at the same moment. Cara's question arrives first, so she gets the yes. Ben gets the answer: wait.](pictures/04-a-lock-2-no-answer.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Ana's question never reaches the server, because the plane has no signal. Ben and Cara ask at the same moment. Cara's question arrives first, so she gets the yes. Ben gets the answer: wait.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Ana's phone has asked, but it has no answer. Cara's phone has the yes. Ben's phone has the answer: wait. A lock needs a round trip: ask, then wait for the reply.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If two phones ask at the same moment, then the server gives the yes to the first question that arrives. The other phone waits.

### 3. One edit after the other <img src="../../assets/badges/lock.svg" height="28" alt="A lock">

![Cara adds jam and gives the lock back. Then Ben gets his yes and adds eggs. Both phones show bread, jam and eggs. Ana's button still spins.](pictures/04-a-lock-3-ana-waits.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Cara adds jam and gives the lock back. Then Ben gets his yes and adds eggs. Both phones show bread, jam and eggs. Ana's button still spins.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Cara's change goes to the server, and the server sends it to Ben: add jam. Then Ben's change goes the same way to Cara: add eggs. Nothing reaches Ana's phone, because the plane has no signal.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If a phone has made its edit, then it gives the lock back. The next phone that asked gets its yes.

### 4. Ana lands <img src="../../assets/badges/lock.svg" height="28" alt="A lock">

![Ana lands. Her phone gets jam and eggs. Her question reaches the server. She gets a yes and adds milk. All three phones show bread, jam, eggs and milk.](pictures/04-a-lock-4-ana-lands.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Ana lands. Her phone gets jam and eggs. Her question reaches the server. She gets a yes and adds milk. All three phones show bread, jam, eggs and milk.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Ana's phone first gets the two changes it missed: add jam and add eggs. Then her question gets a yes. Her change goes to Ben and Cara: add milk.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If a phone cannot reach the server, then it cannot edit. Ana could add milk only after she landed.

Check the three demands from [chapter 01](../01-what-goes-wrong/04-the-question.md):

- ✅ The same list on every phone: yes. Only one phone edits at a time, so all phones end with bread, jam, eggs and milk.
- ✅ Nothing lost by accident: yes. No edit is thrown away.
- ❌ Nobody in charge: no. The server must say yes. On the plane, Ana could not edit at all. She waited the whole flight.

A lock never clashes. But nobody can edit offline.

Databases call this way **pessimistic locking**: ask first, then edit.

Next: Is there a way to keep the server and still edit?

---

[⬅️ Previous: 03 What a server is](03-what-a-server-is.md) | [📖 Contents](README.md) | [Next ➡️ 05 Way 2b: a server sets the order](05-a-server-sets-the-order.md)
