# 10.13 Edge cases and recap

[⬅️ Previous: 12 The market](12-the-market.md) | [📖 Contents](README.md) | [Next ➡️ Chapter 11: Flag](../11-flag/README.md)

Status: written

![Title card: edge cases and recap. What can still go wrong on our list. Then say it back, and test yourself.](pictures/13-edge-cases-and-recap-0-title.svg)

The rules hold in the normal case. Here are five cases at the edge, each on our shopping list. Then a recap, and three questions to test yourself.
Edge cases 1 to 4 come after the cleanup of page [10](10-deletes.md): the old grey rows are gone, and the list shows bread. Edge case 5 goes back to the butter of page [08](08-when-to-use-each.md).
New cards go on counting, delete cards too: Ana#7 is tea. Ben#5 and Cara#3 are rice. Ben#6 is Ben's delete of rice, and Ben#7 is his rice again. Ben#8 is his delete of tea.

## Edge case 1: two people add the same thing <img src="../../assets/badges/deltas.svg" height="28" alt="Operations: send only the change">

![Ben and Cara both add rice at 9:00. Every phone shows one rice row.](pictures/13-edge-cases-and-recap-1-same-add.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Ben and Cara both add rice at 9:00. Every phone shows one rice row.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Two cards: "+ rice Ben#5" and "+ rice Cara#3". Every phone keeps both cards behind the one row.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If two people add the same thing, then a set shows it once. There is no clash to settle.

A list that shows rice twice is a different kind of data, a bag. A page in [Part 4](../../4-more-kinds-of-data/18-more-kinds-of-data/02-bag.md) will show it. That page is coming.

## Edge case 2: delete, then add again <img src="../../assets/badges/deltas.svg" height="28" alt="Operations: send only the change">

![Ben deletes rice at 9:30. His delete card names the two rice cards he saw. At 9:40 he adds rice again. His new card has seen Ana#6, Ben#7 and Cara#3. Rice stays on every phone.](pictures/13-edge-cases-and-recap-2-delete-then-add.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Ben deletes rice at 9:30. His delete card names the two rice cards he saw. At 9:40 he adds rice again. Rice stays on every phone.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** "delete rice Ben#6 (names Ben#5, Cara#3)", then "+ rice Ben#7". The new card has seen Ana#6, Ben#7 and Cara#3. Ben#5 and Cara#3 go. Ben#7 stays.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If a person adds a thing after they saw its delete, then every rule keeps the new add.

Why does remove wins keep it too? Remove wins reads the has-seen list of [page 06](06-each-rule.md). If an add of the same item has a has-seen list that includes the delete, then that add stays. Ben#7 has seen Ben's cards up to Ben#7. That includes Ben#6, the delete. Ana's milk on page 06 had seen only up to Ben#1, so it went.

One textbook set does not allow this: the **two-phase set** (**2P-Set**) of page [07](07-side-by-side.md). In a 2P-Set, a thing that was deleted can never be added again. There, Ben#7 would not bring rice back.

## Edge case 3: a delete card comes before its add <img src="../../assets/badges/hidden-row.svg" height="28" alt="Hidden row">

![Step 1: Cara has no signal. Ana adds tea, and her card reaches Ben. Step 2: Ben deletes tea. His delete reaches Ana, then Ana loses her signal. Step 3: Cara's signal comes back. Ben's outbox sends both cards, and the delete arrives first. Cara keeps a grey row: tea Ana#7. Step 4: the late card + tea Ana#7 arrives, and the phone ignores it.](pictures/13-edge-cases-and-recap-3-delete-comes-first.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Step 1: Cara has no signal. Ana adds tea, and her card reaches Ben. Step 2: Ben deletes tea. His delete reaches Ana, then Ana loses her signal. Step 3: Cara's signal comes back. Ben's outbox sends both cards, and the delete arrives first. Cara keeps a grey row: tea Ana#7. Step 4: the late card "+ tea Ana#7" arrives, and the phone ignores it.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Ana's card is "+ tea Ana#7". Ben's card is "delete tea Ben#8 (names Ana#7)". Cara has not said "got it" for either card, so both wait in Ben's outbox, and Ana's card also waits in Ana's outbox. Ana has no signal now, so only Ben can send to Cara. His outbox sends both cards at once. Nothing in the rules fixes the order in which they arrive. Here the delete arrives first. Cara's phone also keeps the two grey rows of edge case 2: rice Ben#5 and rice Cara#3.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If a delete card names a card the phone has not seen, then the phone keeps the grey row anyway.

The outbox and "got it" rule of page [04](04-deltas-and-arrival.md) makes every card arrive. It does not make them arrive in order. When Ana's signal comes back, her outbox sends her copy of the tea card too. Cara's phone ignores that copy as well.

Without the grey row, tea would appear on Cara's phone only. Her list would differ from the others, and it would stay wrong.

Another fix has a name: **causal delivery**. A phone holds back a card until it has every card that card depends on. Then Cara's phone would wait with Ben's delete until Ana's tea card comes. This chapter keeps the grey row instead.

## Edge case 4: Cara is offline for a week <img src="../../assets/badges/hidden-row.svg" height="28" alt="Hidden row">

![Ana and Ben have seen the deletes. Cara has not confirmed yet. Ana's phone shows bread and rice, and keeps three grey rows: rice Ben#5, rice Cara#3 and tea Ana#7. They cannot go yet.](pictures/13-edge-cases-and-recap-4-cara-offline.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Ana and Ben have seen the deletes. Cara has not confirmed yet. Ana's phone shows bread and rice. It keeps three grey rows. They cannot go yet.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** The deletes of edge cases 2 and 3 left three grey rows: rice Ben#5, rice Cara#3 and tea Ana#7. They wait on every phone. Cara's phone went offline before it confirmed them.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If one phone has not seen a delete, then the grey row waits on every phone.

When Cara comes back, her phone gets the cards and confirms. Then the cleanup of page [10](10-deletes.md) runs.
An app could stop waiting after a time limit. Then a very late phone could bring a deleted item back. Which apps do this: not checked.

## Edge case 5: one phone's clock is wrong <img src="../../assets/badges/deltas--last-writer-wins.svg" height="28" alt="Operations > Last writer wins">

![Ben adds butter at 6:00, but his clock runs two hours fast, so his card says 8:00. Ana deletes butter at 7:00. Last writer wins keeps butter.](pictures/13-edge-cases-and-recap-5-wrong-clock.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Ben adds butter at 6:00, but his clock runs two hours fast, so his card says 8:00. Ana deletes butter at 7:00. Last writer wins keeps butter.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** This is the butter scene of page 08. Ben's card "+ butter Ben#4" says 8:00. Ana's card "delete butter Ana#5 (names Cara#2)" says 7:00.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If a phone's clock is wrong, then last writer wins can pick the wrong edit.

Cara#2 is the old butter card. Ana saw it and bought that butter. She never saw Ben#4.
Butter stays on the list, and someone buys it a second time. Add wins and remove wins do not read the times, so a wrong clock does not change them.

## Say it back <img src="../../assets/badges/all-the-options.svg" height="28" alt="All the options">

![Say it back: send only the change, a card with an id. Apply the cards the same way, in any order. Choose the clash rule on purpose: whose wish wins. Keep a grey row per delete, until all phones saw it.](pictures/13-edge-cases-and-recap-6-say-it-back.svg)

The set, in four lines:

1. Send only the change: a card with an id.
2. Apply the cards the same way, in any order.
3. Choose the clash rule on purpose: whose wish wins.
4. Keep a grey row per delete, until all phones saw it.

## Test yourself

**Question 1.** Offline, Ana adds milk again. Ben deletes the milk he saw. The app uses add wins. Is milk on the list at the end?

Answer: Yes. Ben's delete card names only Ana#1, the milk he saw. Ana's new card, Ana#2, stays. See page [06](06-each-rule.md).

**Question 2.** Why does a phone keep a grey row after a delete?

Answer: So that a late copy of the deleted card is ignored, and a delete that comes before its add still counts (edge case 3). The highest number seen from each writer is not enough: cards can arrive out of order, so that number cannot show gaps. A merge of whole lists needs the record too (page [07](07-side-by-side.md), way 1b, frame 2). Without the grey row, the item comes back. See page [10](10-deletes.md).

**Question 3.** The app uses last writer wins. One phone's clock runs fast. What can go wrong?

Answer: That phone's edits look later than they were. So they can win over edits that really came later. See edge case 5 above.

Next: The set is done. The next chapter is the flag: one box that is on or off.

---

[⬅️ Previous: 12 The market](12-the-market.md) | [📖 Contents](README.md) | [Next ➡️ Chapter 11: Flag](../11-flag/README.md)
