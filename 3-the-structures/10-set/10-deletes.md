# 10.10 Deletes and hidden rows

[⬅️ Previous: 09 A server sets the order](09-a-server-sets-the-order.md) | [📖 Contents](README.md) | [Next ➡️ 11 In real apps](11-in-real-apps.md)

Status: written

## Seen it? Skip <img src="../../assets/badges/seen-it-skip.svg" height="28" alt="Seen it? Skip">

Same as in every structure chapter: a delete leaves a hidden grey row in each phone. It stops a late card. It goes once every phone saw the delete.
[Skip to 11 In real apps](11-in-real-apps.md)

![Title card: deletes and hidden rows. A delete leaves a hidden mark in every phone. Why it is there, and when it can go.](pictures/10-deletes-0-title.svg)

On page 05, Ben deleted milk, and we said a delete leaves a mark. This page shows that mark.
We go back to page [04](04-deltas-and-arrival.md), test 2. Ana's card "+ milk Ana#1" reached Ben through Cara. Ben's "got it" did not reach Ana: she had no signal. So Ana#1 is still in her outbox.
On page 04, her signal came back next, in test 3. This time, Ben deletes milk first. There is one milk card, Ana#1. Ana has not added milk again.

### 1. Two things: a delete card and a hidden row <img src="../../assets/badges/hidden-row.svg" height="28" alt="Hidden row">

![Left: the delete card, an envelope. It is one card. The outbox sends it until every phone says "got it". Right: the hidden row, a grey row in Ben's phone. It stays.](pictures/10-deletes-1-two-things.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Left: the delete card, an envelope. It is one card. The outbox sends it until every phone says "got it". Right: the hidden row, a grey row in Ben's phone. It stays.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** The delete card says "delete milk Ben#2 (names Ana#1)". The grey row says "milk Ana#1 was deleted".

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If a phone gets a delete card, then it keeps a grey row for each card the delete names.

The delete card is a message. The grey row is a memory. They are easy to mix up, so the pictures draw them differently.

### 2. Ben deletes milk <img src="../../assets/badges/hidden-row.svg" height="28" alt="Hidden row">

![Before: Ben's phone shows bread, milk and eggs. He taps the trash can on milk. After: he sees bread and eggs. His phone keeps a grey row: milk Ana#1.](pictures/10-deletes-2-ben-deletes-milk.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Before: Ben's phone shows bread, milk and eggs. He taps the trash can on milk. After: he sees bread and eggs. His phone keeps a grey row: milk Ana#1.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Ben's phone writes the delete card "delete milk Ben#2 (names Ana#1)". Cara has a signal, so it reaches her, and her phone keeps the same grey row. Ana still has no signal, so the card cannot reach her. It waits in Ben's outbox.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If an item is deleted, then the screen drops it, but the phone keeps a grey row for it.

### 3. A late card arrives <img src="../../assets/badges/hidden-row.svg" height="28" alt="Hidden row">

![Ana's signal comes back. Her outbox sends the card + milk Ana#1 to Ben again, late. Ben's phone shows bread and eggs, and keeps the grey row milk Ana#1. Ben's outbox sends his delete card to Ana. What does Ben's phone do with the late card?](pictures/10-deletes-3-a-late-card.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Ana's signal comes back. Her outbox sends the card "+ milk Ana#1" to Ben again, late. What does Ben's phone do with it?

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** On page 04, test 2, Ben's "got it" for Ana#1 did not reach Ana. So the card is still in her outbox. Then Ben deleted milk, in frame 2. Now Ana's signal is back, and her outbox sends Ana#1 to Ben again. It is the same card, with the same id. At the same time, Ben's outbox sends his delete card to Ana.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If a phone has not heard "got it" from every phone, then it sends the card again. So a deleted card can come back to a phone.

On page 04, test 3, this second copy came before any delete, and Ben's phone ignored a card it already held. But Ben's phone no longer holds Ana#1: he deleted it. So what tells his phone to ignore it?

### 4. With and without the grey row <img src="../../assets/badges/hidden-row.svg" height="28" alt="Hidden row">

![Left, with the grey row: the late card is ignored, and milk stays gone. Right, without it: the late card is applied, and milk comes back.](pictures/10-deletes-4-with-and-without.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Left, with the grey row: the late card is ignored, and milk stays gone. Right, without it: the late card is applied, and milk comes back.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Left: the grey row says Ana#1 was deleted, so the phone drops the card. It says "got it", and the card leaves Ana's outbox. Ana's phone gets the delete card and keeps the same grey row. Right: nothing says Ana#1 was deleted, so the phone adds milk again.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If a late card is one that was deleted, then the grey row makes the phone ignore it.

The amber boxes mark the row where the two endings differ: a grey row on the left, milk back on the right.
Without the grey row, a deleted item comes back. Ben bought the milk. Nobody wanted it on the list again.

Ben's phone has seen Ana#1. So why can it not drop the copy for that reason alone? A "has seen" list keeps only the highest number from each writer. That is enough only if cards arrive in order. They do not always: a delete can even come before its add ([page 13, edge case 3](13-edge-cases-and-recap.md)). Then the highest number cannot show which cards are still missing. And when whole lists merge, the list itself must say that milk was deleted ([page 07](07-side-by-side.md), way 1b, frame 2). So each phone keeps a record of each deleted id: the grey row.

### 5. Grey rows pile up <img src="../../assets/badges/hidden-row.svg" height="28" alt="Hidden row">

![Ben's phone shows only bread. It keeps four grey rows: milk, eggs, jam and butter. Each day, one more delete adds one more grey row.](pictures/10-deletes-5-pile-up.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Ben's phone shows only bread. It keeps four grey rows: milk, eggs, jam and butter. Each day, one more delete adds one more grey row.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Four grey rows: milk Ana#1, eggs Ben#1, jam Cara#1, butter Cara#2. Every phone keeps the same four.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If every delete leaves a grey row, then the list gets shorter, but the phone's data grows.

A shopping list sees many deletes: you buy a thing, you delete it. After a year, the grey rows can be far more than the items you see.

### 6. Cleanup <img src="../../assets/badges/hidden-row.svg" height="28" alt="Hidden row">

![Ana, Ben and Cara each confirm: saw all four deletes, nothing older left to send. The four grey rows milk Ana#1, eggs Ben#1, jam Cara#1 and butter Cara#2 go into the trash can. Ben's phone has 0 grey rows.](pictures/10-deletes-6-cleanup.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Ana, Ben and Cara each confirm: saw all four deletes, nothing older left to send. The four grey rows go into the trash can. Ben's phone has 0 grey rows.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Each phone tells the others which cards it has seen, and that its outbox holds no older card. Then no late copy of milk Ana#1, eggs Ben#1, jam Cara#1 or butter Cara#2 can still come. So all four grey rows go, on every phone.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If every phone has seen a delete and sent its older cards, then the grey row of that delete can go.

Here every phone confirmed all four deletes, so all four grey rows go. If a phone had not confirmed one delete yet, then only that grey row would stay.

The official words for this frame:

- A grey row is a **tombstone**. Cleanup is **garbage collection**.
- "Which cards it has seen" is sent as a **version vector**: for each writer, the highest card number the phone has seen. [Part 1, chapter 04, page 04](../../1-the-idea/04-the-clock/04-other-clocks.md) shows one. Here it is used only for the cleanup: it tells when no late copy can still come.
- A delete is **causally stable** when every phone has seen it and no phone still holds an older card in its outbox. Only then can its tombstone go.

What if one phone stays offline for a week? Then the grey rows must wait for it. Page [13 Edge cases](13-edge-cases-and-recap.md) shows it.

Next: Who uses one shopping list ("bread") in real apps?

---

[⬅️ Previous: 09 A server sets the order](09-a-server-sets-the-order.md) | [📖 Contents](README.md) | [Next ➡️ 11 In real apps](11-in-real-apps.md)
