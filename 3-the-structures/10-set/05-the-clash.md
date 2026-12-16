# 10.05 The clash

[⬅️ Previous: 04 Operations and arrival](04-deltas-and-arrival.md) | [📖 Contents](README.md) | [Next ➡️ 06 Each rule, walked through](06-each-rule.md)

Status: written

![Title card: the clash. Two changes to the same item: milk. One adds it, one deletes it.](pictures/05-the-clash-0-title.svg)

So far each person changed a different thing. Now two people change the same thing: milk.
We start again from a list with three things on it.

### 1. Who has what <img src="../../assets/badges/the-clash.svg" height="28" alt="The clash">

![All three phones show bread, milk and eggs. Then all three phones go offline.](pictures/05-the-clash-1-who-has-what.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** All three phones show bread, milk and eggs. Then all three phones go offline.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Every phone holds the same two cards: "+ milk Ana#1" and "+ eggs Ben#1". Bread was on the list from the start.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If all phones hold the same cards, then they show the same list.

### 2. Ana adds milk again, at 6:00 <img src="../../assets/badges/the-clash.svg" height="28" alt="The clash">

![Ana is at home, offline. She plans a cake and needs more milk. She adds milk again. Her screen still shows one milk row.](pictures/05-the-clash-2-ana-adds-again.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Ana is at home, offline. She plans a cake and needs more milk. Milk is on the list already, so she adds it again. Her screen still shows one milk row.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Behind the row, Ana's phone now holds two cards for milk: the old Ana#1 and the new Ana#2, made at 6:00.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If a person adds a thing, then the phone makes a new card with a new id. This holds even for a thing already in the list.

A set holds each thing once, so the screen shows one milk. The phone still keeps both cards.

### 3. Ben deletes milk, at 7:00 <img src="../../assets/badges/the-clash.svg" height="28" alt="The clash">

![Ben is in the shop, offline. He buys the milk he sees on the list. He taps the trash can on milk. Milk leaves his screen.](pictures/05-the-clash-3-ben-deletes.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Ben is in the shop, offline. He buys the milk he sees on the list. He taps the trash can on milk. Milk goes into the trash can and leaves his screen.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Ben's phone writes a delete card: "delete milk Ben#2 (names Ana#1)", at 7:00. Its own id is Ben#2, as on page 04. It names only the card Ben saw, Ana#1. That is the milk he bought.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If a person deletes a thing, then the delete card names the cards that person saw.

Ben never saw Ana#2. It is still in Ana's outbox. So his delete card cannot name it.

A delete also leaves a mark in each phone. We come back to it on page [10 Deletes and hidden rows](10-deletes.md).

### 4. Cara adds jam, at 8:00. The clash <img src="../../assets/badges/the-clash.svg" height="28" alt="The clash">

![Cara adds jam. Now the three phones show three different lists.](pictures/05-the-clash-4-the-clash.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Cara adds jam. Now the three phones show three different lists.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Three cards wait: "+ milk Ana#2" at 6:00, "delete milk Ben#2 (names Ana#1)" at 7:00, "+ jam Cara#1" at 8:00.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If two cards say different things about one item, then a clash rule must decide.

Ana says: add milk. Ben says: delete milk. The same item, two answers.

Ana made her card without seeing Ben's. Ben made his without seeing Ana's. Such cards are **concurrent**: neither person had seen the other's change. Concurrent cards about one item are a **conflict**. This book calls it a **clash**. Jam is not part of the clash: nobody else touched jam.

### 5. Cara's own question: one milk or two? <img src="../../assets/badges/the-clash.svg" height="28" alt="The clash">

![The signal comes back. Two milk cards reach Cara: + milk Ana#2 and Ben's delete card Ben#2. The app uses add wins. Cara's phone shows one milk row.](pictures/05-the-clash-5-one-milk-or-two.svg)

Cara's phone shows milk. Now Ana's new milk card comes. Will Cara see milk once or twice? And what does Ben's delete do?
To answer, we must pick a clash rule. This frame uses the rule **add wins**. Page 06 walks every rule through.

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** The signal comes back. Two milk cards reach Cara's phone. Her phone shows one milk row.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Cara's phone gets "+ milk Ana#2" at 6:00 and "delete milk Ben#2 (names Ana#1)" at 7:00. With add wins, the delete removes only Ana#1, the card it names. Ana#1 becomes a grey row. "+ milk Ana#2" stays. It is the card behind the one milk row.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If two add cards are for the same thing, then a set shows that thing once.

The grey row has an official name: a **tombstone**. It is the mark a deleted card leaves on each phone. Page [10](10-deletes.md) shows why the phone keeps it.

Before the delete came, Cara's phone held two add cards for milk, Ana#1 and Ana#2. It still showed one milk row.
Two adds of the same thing are not a clash. Only an add and a delete clash. A list that shows milk twice is a different kind of data, a bag. A page in [Part 4](../../4-more-kinds-of-data/18-more-kinds-of-data/02-bag.md) will show it. That page is coming.
With the rules remove wins and last writer wins, Cara's phone shows no milk at the end. Page 06 shows why.

Next: How does each rule settle it?

---

[⬅️ Previous: 04 Operations and arrival](04-deltas-and-arrival.md) | [📖 Contents](README.md) | [Next ➡️ 06 Each rule, walked through](06-each-rule.md)
