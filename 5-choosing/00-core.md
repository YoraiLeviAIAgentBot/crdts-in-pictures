# 00 Not a CRDT, and how to choose, in about 12 minutes

[⬅️ Previous: Part 5: Choosing](README.md) | [📖 Contents](README.md) | [Next ➡️ Chapter 19: Outside CRDTs](19-outside-crdts/README.md)

Status: written

About 12 minutes at speaking speed (measured: 11.8).

This page tells what to do when a CRDT is the wrong tool. Four other tools exist. Each one solves a problem that CRDTs do not. You learn four official words: **operational transformation**, **consensus**, **three-way merge** and **event sourcing**. At the end you have a short walk of questions to choose with.

Ana, Ben and Cara share a list on their phones. Each change is a small card, an **operation**, with an id like Ana#1. Each phone keeps its own copy, a **replica**. A CRDT lets every phone take any card at any time, and all phones end with the same list. That is its strength. Some problems need more than that.

## Problem 1: the numbers must keep a promise

<img src="../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** The three share a budget for the trip: 100 euros. Ana's screen says "left: 100". Ben's screen says "left: 100". Both are offline.

<img src="../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Ana pays 70 for the tickets. Her phone makes the card "spend 70 Ana#1". Ben pays 60 for food. His phone makes the card "spend 60 Ben#1". Neither saw the other's card.

<img src="../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If two phones spend while offline, then each phone checks the balance alone, and each check passes.

The signal comes back. The cards travel. Every phone adds both: 100 - 70 - 60 = -30. All phones agree, so the CRDT worked. But the promise "never below zero" is broken. A CRDT cannot undo this. Each phone said yes before it knew about the other card.

### Consensus <img src="../assets/badges/a-server.svg" height="28" alt="A server">

The fix is to ask before you spend. This is **consensus**: a group of computers agrees on one answer before anyone acts on it. A common form needs more than half of the computers to say yes.

Now we walk the same trip with consensus. The budget lives on five servers. A spend card must win a vote of at least three.

1. Ana taps "pay 70". Her phone sends the card to the servers. It cannot spend alone.
2. Three servers answer yes. Each one says: "100 left, so 70 is fine." The servers agree that Ana's card comes first. That shared order is the answer they reach.
3. The balance is now 30.
4. Ben taps "pay 60". His phone sends the card. It comes second. The servers say: "30 left, so 60 is not fine." Ben's screen shows "refused".
5. The balance stays at 30. It never goes below zero.

<img src="../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If an action must not break a limit, then the group agrees on the order of cards before any card counts.

The price is clear. Ben must reach the servers to spend. If fewer than three servers answer, then nobody can spend. Offline work stops. A CRDT never stops, because it never asks.

**When to pick it:** pick consensus when one wrong yes costs more than a short wait. Money, seats on a flight and "only one winner" claims are typical. Real systems use named recipes for it, such as Paxos and Raft. We have not checked how a given bank builds its own system.

## Problem 2: two people type in the same sentence

<img src="../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** The three edit one line of text: "Meet at 5". Ana and Ben both see it. Ana wants "Meet at 5 pm". Ben wants "Meet now at 5".

<img src="../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Ben's card says "insert 'now ' at place 5". Ana's card says "insert ' pm' at place 9". A place is a number: how many letters come before it. Both cards use the old line.

<img src="../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If a card names a place, then the place only means something for the line it was made on.

Now one server sits in the middle and sees every card in a single order. Ben's card arrives first. The line becomes "Meet now at 5". Then Ana's card arrives, unchanged. Count the letters of "Meet now at 5". The first 9 are "Meet now " (M, e, e, t, space, n, o, w, space). Place 9 is the spot before "at 5". So the card puts " pm" there, and the line reads "Meet now  pmat 5". The line breaks.

### Operational transformation (OT) <img src="../assets/badges/server-order.svg" height="28" alt="A server sets the order">

The fix is to **transform** the later card. This is **operational transformation**, or **OT**. The server rewrites Ana's card, so it fits the line as it is now. A server that only sets the order (way 2b) does not rewrite cards. OT does both: it sets the order and it rewrites.

1. Ben's card is first. The server applies it. The line is "Meet now at 5".
2. The server sees that Ben's card added 4 letters ("now ") before Ana's place 9.
3. The server shifts Ana's card by 4. It becomes "insert ' pm' at place 13". "Meet now at 5" has 13 letters, so place 13 is the end.
4. The server applies it. The line is "Meet now at 5 pm". Every phone gets the same line.

<img src="../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If an earlier card moved the text, then the server shifts the later card by the same amount.

OT is a different answer to the same problem a CRDT solves. Most OT systems use one server in the middle to put the cards in order. OT without a server exists; we have not checked it. A CRDT gives each letter its own id, so no shifting is needed. Google Docs is the well-known user of OT. We read this second-hand and have not checked it on the vendor's page.

**When to pick it:** pick OT when you already have a server in the middle and the data is text. The shifting rules grow hard when there are many kinds of change. A slow walk-through is coming, as page 19.01.

## Problem 3: people work for days, then bring their versions together

<img src="../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** The three write the trip plan as a file. On Monday it has three lines: "Day 1: museum", "Day 2: beach", "Day 3: train". Each person keeps a full copy.

<img src="../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** On Tuesday, Ana changes line 1 to "Day 1: museum at 10". Ben changes line 3 to "Day 3: bus". Nobody sends cards. Each person only has the new file.

<img src="../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If you hold only whole versions, then you have no cards to replay.

### Three-way merge <img src="../assets/badges/the-app-decides.svg" height="28" alt="The app decides">

To merge, take three versions. The Monday file is the **base**: the last version both people started from. Ana's file is "mine". Ben's file is "theirs". This is a **three-way merge**.

1. Compare the base with Ana's file. Only line 1 changed.
2. Compare the base with Ben's file. Only line 3 changed.
3. The changes do not overlap, so take both. The result has line 1 from Ana and line 3 from Ben.
4. Now Cara changes line 3 to "Day 3: taxi". Merge Ben's file with hers, with the same base. Both changed line 3, in different ways.
5. The tool cannot choose. It marks the line as a **conflict** and asks a person to decide.

<img src="../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If two versions changed different parts of the base, then take both. If they changed the same part, then a person decides.

Git works this way. A merge in git usually uses the last common version of the two branches as the base. We know this from using git. We have not checked it against the git manual for this page.

**When to pick it:** pick three-way merge when people work apart for a long time, and a person can read the clash. A CRDT would decide alone. Here the person decides.

## Problem 4: you need to know how you got here

<img src="../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** The trip budget shows "left: 30". Cara asks: "Who spent what, and when?" The screen has only the number.

<img src="../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** The phones keep the number 30 and nothing else. The cards that made 30 are gone.

<img src="../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If you keep only the result, then you lose the story that made it.

### Event sourcing

The fix is to keep the cards, and not the result. This is **event sourcing**. The log of cards is the truth. The number is computed from the log.

1. The log holds: "start 100", "spend 70 Ana#1", "spend refused Ben#1" (its own event, not the spend card).
2. To show the balance, a phone reads the log from the top and adds up. It gets 30.
3. Cara asks her question. The phone shows the log. She sees who spent, and when.
4. The refusal is an event too. The log shows that Ben tried, and that the budget said no.

<img src="../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If the log of cards is the truth, then every state can be rebuilt, and every past state can be shown.

Event sourcing does not settle clashes by itself. It only keeps the cards. You still need a rule, such as a CRDT, consensus or a three-way merge, to say which cards count. An operation-based CRDT keeps a log of cards, so it already does some of this. A state-based CRDT does not. The difference is the aim: here the log is kept on purpose, to answer questions.

**When to pick it:** pick event sourcing when you must answer "how did we get here?", for audits, undo or a history.

## How to choose: five questions

Ask these of your own problem, in this order.

1. **Must a rule hold at all times, such as "never below zero"?** If yes, then use consensus. If no, go on.
2. **Is there one server, and is the data text?** If yes, then OT is a good fit. If no, go on.
3. **Do people work apart for days, and can a person read a clash?** If yes, then use a three-way merge. If no, go on.
4. **Is every phone allowed to change anything, at any time, even offline?** If yes, then use a CRDT. Chapter 10 tells you which rules a shared set needs. The pages for the other kinds of data are coming.
5. **Must you show how you got here?** If yes, then add event sourcing on top of your pick.

The last step is the only one that adds to the others. The first four choose between tools. They are not all or nothing: a trip app can use consensus for the budget, and a CRDT for the shopping list.

[Chapter 19](19-outside-crdts/README.md) will walk each tool slowly. [Chapter 20](20-how-to-choose/README.md) will walk the choice on real apps. Both are coming.

## Check yourself

These questions are not part of the 10 minutes. Answer each one, then read the answer.

**Question 1.** Why did the CRDT break "never below zero"?

Answer: Each phone checked the balance alone. Each check passed. After the cards met, the sum was -30.

**Question 2.** Why does consensus stop Ben from spending offline?

Answer: A spend counts only when most servers say yes. A phone that cannot reach them cannot spend (Problem 1).

**Question 3.** What does OT do to Ana's card?

Answer: It shifts the place in the card by the letters that an earlier card added (Problem 2).

**Question 4.** In a three-way merge, when does a person decide?

Answer: When two people changed the same part of the base (Problem 3).

**Question 5.** Does event sourcing settle clashes?

Answer: No. It keeps the cards. You still need a rule for which cards count (Problem 4).

Next: Chapter 19 will walk each of the four tools slowly. It is coming.

---

[⬅️ Previous: Part 5: Choosing](README.md) | [📖 Contents](README.md) | [Next ➡️ Chapter 19: Outside CRDTs](19-outside-crdts/README.md)
