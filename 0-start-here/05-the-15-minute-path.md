# 05 The 15-minute path: the whole idea in nine steps

[⬅️ Previous: 04 The words: plain word and official term](04-the-words.md) | [📖 Contents](README.md) | [Next ➡️ Part 1: The idea](../1-the-idea/README.md)

Status: written

This page tells the whole idea of the book in nine steps, with one story: Ana, Ben and Cara share one shopping list.
Each step is one problem, one picture, and the official words that the problem brings. A link goes to the page that walks the step frame by frame.

Reading time: about 15 minutes, at the speed of speech (150 words a minute, 10 seconds a picture). We counted the nine steps and their pictures, not the questions at the end.

## 1. What goes wrong: the copies drift apart <img src="../assets/badges/the-setup.svg" height="28" alt="The setup">

![Now no two phones match: Ana's shows bread and milk, Ben's shows bread and eggs, Cara's shows only bread.](pictures/05-the-15-minute-path-1-the-copies-drift-apart.svg)

Ana is on a plane and adds milk. Ben is in a tunnel and adds eggs. Each edit waits in its phone's **outbox**, the cards the phone still has to send. Now no two phones match: Ana's shows bread and milk, Ben's shows bread and eggs, Cara's shows only bread.
If phones edit while they are offline, then their lists drift apart.

Each phone keeps its own copy of the list. One copy on one device is a **replica**.
The goal: when the signal comes back, every replica shows the same list.

Walk it frame by frame: [01.03 Two edits, two lists](../1-the-idea/01-what-goes-wrong/03-two-edits-two-lists.md).

## 2. Three ways to share an edit <img src="../assets/badges/all-the-options.svg" height="28" alt="All the options">

![Five tiles, one for each way, each with its effect on milk.](pictures/05-the-15-minute-path-2-three-ways.svg)

Five tiles, one for each way, each with its effect on milk. Ways 1 and 2 each come in two kinds.
Way 1: each phone sends its whole list. If the newest list wins (1a), then Ana's milk is lost. If the phones merge the lists (1b), then milk and eggs both stay.
Way 2: a **server**, one computer in the middle, settles the edits. With a lock (2a), a phone asks first and edits only after a yes. Or the server numbers every change (2b). If a phone has no signal, then it cannot reach the server.
Way 3: each phone sends only its change, as a small card.

Way 1b is **state-based**: the whole list is the **state**, and the merge is a **join**.
A join keeps every item of both lists, in any order, and merging twice changes nothing.
Each card of way 3 is an **operation**. The rest of this page follows way 3.
A plain merge has one gap: a deleted item comes back. The fix is a grey row for each delete, kept inside the lists: [10.07 Side by side](../3-the-structures/10-set/07-side-by-side.md), way 1b, frame 2.

Walk it frame by frame: [02.02 Way 1](../1-the-idea/02-three-ways-to-share/02-newest-list-wins.md), [02.05 Way 2b](../1-the-idea/02-three-ways-to-share/05-a-server-sets-the-order.md).

## 3. One card, one id <img src="../assets/badges/deltas.svg" height="28" alt="Operations: send only the change">

![Ana's add is one card: + milk Ana#1. A delete is a card too, and it names the card it removes.](../1-the-idea/03-deltas-and-ids/pictures/02-the-id-1-who-and-number.svg)

Ana's add is one card: "+ milk Ana#1". A delete is a card too, and it names the card it removes.
If a person makes a change, then the phone makes one card with a new id: the writer's name and a number.

The id is a **unique tag**. Papers call a pair like Ana#1 a **dot**.
The name part is the **replica ID** (Automerge calls it the actor ID, Yjs the clientID).

Walk it frame by frame: [03.02 The id on every card](../1-the-idea/03-deltas-and-ids/02-the-id.md).

## 4. Every card arrives, and counts once <img src="../assets/badges/deltas.svg" height="28" alt="Operations: send only the change">

![Ana never heard Ben's got it, so her outbox sends the card again. Ben's phone has seen Ana#1 already, so it ignores the copy. Ben says got it again, but Ana's signal drops first. So Ana#1 stays in her outbox.](pictures/05-the-15-minute-path-4-the-same-card-twice.svg)

Ana's card reached Ben through Cara. Ana never heard Ben's "got it", so her outbox sends the card again. Ben's phone has seen Ana#1 already, so it ignores the copy.
Ben says "got it" again, but Ana's signal drops first. So Ana#1 stays in her outbox.
If a card comes twice, then the phone applies it once.

A "got it" is an **acknowledgement** (**ack**). The outbox sends a card until every phone says "got it". So every card reaches every phone in the end: this promise is **reliable broadcast**.
So a card can arrive more than once: **at-least-once delivery**.
Twice is the same as once, because of the id: the apply is **idempotent**. A card applied twice can do harm: a counter would count it twice.
The order does not matter either: milk then eggs gives the same list as eggs then milk. That is **commutative**.

Walk it frame by frame: [03.03 Apply every card](../1-the-idea/03-deltas-and-ids/03-apply-every-card.md), [03.04 Three tests](../1-the-idea/03-deltas-and-ids/04-three-tests.md).

## 5. The promise has a name <img src="../assets/badges/same-on-all.svg" height="28" alt="Same on all phones">

![All three phones hold the same two cards. All three show bread, milk and eggs.](../1-the-idea/03-deltas-and-ids/pictures/05-the-promise-has-a-name-1-convergence.svg)

All three phones hold the same two cards. All three show bread, milk and eggs.
If phones hold the same cards, then they show the same list.

This promise is **convergence**. Data built to keep it is a **CRDT** (Conflict-free Replicated Data Type).
Way 3 is an **operation-based CRDT**. Way 1b is a **state-based CRDT**. With deletes, a plain merge needs grey rows too (step 2).

Walk it frame by frame: [03.05 The promise has a name](../1-the-idea/03-deltas-and-ids/05-the-promise-has-a-name.md).

## 6. Two changes clash <img src="../assets/badges/the-clash.svg" height="28" alt="The clash">

![All three phones are offline. Ana needs milk for a cake, so she adds milk again: + milk Ana#2. Ben buys the milk he sees and deletes it: delete milk Ben#2 (names Ana#1). Cara adds jam.](pictures/05-the-15-minute-path-6-two-changes-clash.svg)

All three phones are offline. Ana needs milk for a cake, so she adds milk again: "+ milk Ana#2". Ben buys the milk he sees and deletes it: "delete milk Ben#2 (names Ana#1)". Cara adds jam.
Ben never saw Ana#2, so his delete cannot name it.
If two people change the same item without seeing each other's change, then the cards clash.

Such cards are **concurrent**: neither writer had seen the other's card. Concurrent cards about one item are a **conflict**.

Walk it frame by frame: [10.05 The clash](../3-the-structures/10-set/05-the-clash.md).

## 7. Which card came first? Three clocks <img src="../assets/badges/deltas--last-writer-wins.svg" height="28" alt="Operations > Last writer wins">

![Both cards get count 2, so the counter cannot say which came first.](pictures/05-the-15-minute-path-7-three-clocks.svg)

Clock 1 is the time of day: Ana's card says 6:00, Ben's says 7:00. If one card has a later time, then it wins. This rule is **last writer wins** (**LWW**). But if a phone clock runs fast, then the wrong card wins.
Clock 2 is a counter: each card gets one more than the highest count its phone has seen. This is a **Lamport clock**. Both cards get count 2, so the counter cannot say which came first.
Clock 3 is a list: for each writer, the highest number the phone has seen. This is a **version vector**. Ana's card carries {Ana: 2, Ben: 1}. Ben's card carries {Ana: 1, Ben: 2}.
If each list is higher in one place, then neither writer saw the other card: the cards are concurrent.

If two counts are equal, then the lower id comes first: names first, then numbers. This **tie-break** puts Ana#2 first, by name, not by time. It only gives every phone the same order. What that order means for milk is the team's rule, in step 8.

Walk it frame by frame: [04.02 A time stamp](../1-the-idea/04-the-clock/02-time-stamps.md), [04.03 Wrong clocks](../1-the-idea/04-the-clock/03-wrong-clocks.md), [04.04 Other clocks](../1-the-idea/04-the-clock/04-other-clocks.md).

## 8. A rule is a choice <img src="../assets/badges/deltas--add-wins.svg" height="28" alt="Operations > Add wins"> <img src="../assets/badges/deltas--remove-wins.svg" height="28" alt="Operations > Remove wins"> <img src="../assets/badges/deltas--last-writer-wins.svg" height="28" alt="Operations > Last writer wins">

![Add wins: the delete removes only what it names, Ana#1. Ana#2 stays, so milk stays. Remove wins: the delete also removes every milk add whose has-seen list does not include the delete. Milk goes. Jam stays. Last writer wins: 7:00 is later than 6:00. Milk goes.](pictures/05-the-15-minute-path-8-a-rule-is-a-choice.svg)

Every phone holds the three cards of step 6. Each row of the picture is one rule.
Ana's new card carries "has seen: Ana#2, Ben#1". That is its version vector of step 7, written as {Ana: 2, Ben: 1}.
Add wins: the delete removes only what it names, Ana#1. Ana#2 stays, so milk stays.
Remove wins: the delete also removes every milk add whose has-seen list does not include the delete. Milk goes. Jam stays.
Last writer wins: 7:00 is later than 6:00. Milk goes.
If every phone uses the same rule, then every phone ends on the same list. The team picks which wish wins.

The rule is a **conflict resolution rule**. A set with add wins is an **add-wins set**, also called an **OR-Set** (observed-remove set). A set with remove wins is a **remove-wins set**. Last writer wins, item by item, gives an **LWW element set**.

Walk it frame by frame: [05.03 A rule is a choice](../1-the-idea/05-same-is-not-right/03-a-rule-is-a-choice.md), [10.06 Each rule](../3-the-structures/10-set/06-each-rule.md).

## 9. A delete leaves a mark <img src="../assets/badges/hidden-row.svg" height="28" alt="Hidden row">

![With a grey row milk Ana#1, Ben's phone knows that card was deleted. Without it, milk comes back.](pictures/05-the-15-minute-path-9-a-delete-leaves-a-mark.svg)

Ben deleted milk Ana#1 (step 6). The card is still in Ana's outbox (step 4). Her signal comes back, and it sends the card again, late.
In step 4 Ben's phone knew Ana#1 because the card was on its list. The delete took the card off the list. So something else must remember the id.
With a grey row "milk Ana#1", Ben's phone knows that card was deleted. Without it, milk comes back.
If a late card is one that was deleted, then the grey row makes the phone ignore it.

Why not use the version vector of step 7? It keeps only the highest number from each writer. Cards can arrive out of order, even a delete before its add. Then that number cannot show which cards are missing. So each phone keeps a record of each deleted id.

The grey row is a **tombstone**. Grey rows pile up, so the phones clean them up.
If every phone has seen a delete and sent its older cards, then the delete is **causally stable**, and its tombstone can go. This cleanup is **garbage collection**.

Walk it frame by frame: [10.10 Deletes and hidden rows](../3-the-structures/10-set/10-deletes.md).

## What you have now

You know the main words of the field, in the order the problems bring them. Page [04 The words](04-the-words.md) lists them all.
The book walks each step slowly. Read on with Part 1, or go to [chapter 10 Set](../3-the-structures/10-set/README.md) for the shopping list alone.

## Check yourself

These questions are not part of the 15 minutes. Answer each one, then read the answer.

**Question 1.** Why does each card carry an id like Ana#1?

Answer: So that every phone can tell the cards apart. A copy of a card has the same id, so the phone applies it once (step 4).

**Question 2.** Ana's card comes twice. Why does that do no harm?

Answer: The phone has seen that id already, so it ignores the copy. The apply is idempotent (step 4).

**Question 3.** Why not let the card with the later time of day win?

Answer: Phone clocks can be wrong. If a clock runs fast, then the wrong card wins (step 7).

**Question 4.** Ana's card and Ben's delete both have count 2. Which one does the tie-break put first?

Answer: Ana's card. The tie-break compares the ids: names first, then numbers. Ana#2 comes before Ben#2 (step 7). Whether milk stays is then the team's rule (step 8).

**Question 5.** Why does a phone keep a grey row after a delete?

Answer: A late copy of the deleted card can still come. The grey row makes the phone ignore it. Without it, milk comes back (step 9).

Next: So what goes wrong when people share a list?

---

[⬅️ Previous: 04 The words: plain word and official term](04-the-words.md) | [📖 Contents](README.md) | [Next ➡️ Part 1: The idea](../1-the-idea/README.md)
