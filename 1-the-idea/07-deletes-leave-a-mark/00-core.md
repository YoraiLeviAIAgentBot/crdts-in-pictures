# 07.00 Deletes come back, in about 11 minutes

[⬅️ Previous: Chapter 07: Deletes leave a mark](README.md) | [📖 Contents](README.md) | [Next ➡️ 01 A delete card and a hidden row are two things](01-two-things.md)

Status: written

About 11 minutes at speaking speed (measured: 11.0).

This page tells one story. A late card brings back an item that someone deleted. You see why, what stops it, and when the fix can go. You learn four official words on the way: **tombstone**, **causal delivery**, **causal stability** and **garbage collection**.

We use the same story as the 15-minute path. Ana, Ben and Cara share one shopping list. Each change is a small card, an **operation**, with an id like Ana#1. A card stays in its writer's outbox until every phone said "got it". If a phone has no signal, then it cannot send.

## The story

### 1. Ben deletes milk <img src="../../assets/badges/hidden-row.svg" height="28" alt="Hidden row">

![Before: Ben's phone shows bread, milk and eggs. He taps the trash can on milk. After: he sees bread and eggs. His phone keeps a grey row: milk Ana#1.](../../3-the-structures/10-set/pictures/10-deletes-2-ben-deletes-milk.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Ben's screen shows bread, milk and eggs. He taps the trash can on milk. Milk leaves his screen.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Ana added milk earlier, with the card "+ milk Ana#1". Ben's phone makes the delete card "delete milk Ben#2 (names Ana#1)". It reaches Cara. Ana has no signal, so the card waits in Ben's outbox. Ana's "+ milk Ana#1" also still waits in her outbox: Ben's "got it" never reached her.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If a person deletes a thing, then the delete card names the cards that person saw.

### 2. A late copy arrives <img src="../../assets/badges/hidden-row.svg" height="28" alt="Hidden row">

![Ana's signal comes back. Her outbox sends the card + milk Ana#1 to Ben again, late. Ben's phone shows bread and eggs, and keeps the grey row milk Ana#1. Ben's outbox sends his delete card to Ana. What does Ben's phone do with the late card?](../../3-the-structures/10-set/pictures/10-deletes-3-a-late-card.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Ana's signal comes back. Ben's screen shows bread and eggs. A card is on its way to him.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Ana's outbox still holds "+ milk Ana#1". It has not heard "got it" from every phone. So it sends the card again. It is the same card, with the same id. Ben's phone no longer holds Ana#1, because he deleted it.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If a phone has not heard "got it" from every phone, then it sends the card again. So a deleted card can come back to a phone.

The outbox is not a fault: it makes every card arrive in the end. But Ben's phone must now tell a new card from a late copy of a deleted card.

### 3. Without a mark, milk comes back <img src="../../assets/badges/hidden-row.svg" height="28" alt="Hidden row">

![Left, with the grey row: the late card is ignored, and milk stays gone. Right, without it: the late card is applied, and milk comes back.](../../3-the-structures/10-set/pictures/10-deletes-4-with-and-without.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Two endings, side by side. Right: Ben's phone has no mark, and milk appears again on his screen. Left: Ben's phone has a mark, and milk stays gone.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Right: nothing says that Ana#1 was deleted. The phone sees a card with an id it does not hold, so it adds milk. Left: the phone holds a grey row, "milk Ana#1 was deleted". It drops the late card and says "got it". The card leaves Ana's outbox. Ana's phone then gets the delete card and keeps the same grey row.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If a late card is one that was deleted, then the grey row makes the phone ignore it.

The grey row has an official name. It is a **tombstone**. Each phone keeps one for every id that was deleted. The delete card is a message. The tombstone is a memory. Do not mix them up.

## Why the has-seen list is not enough

Each phone keeps a has-seen list of the cards it has seen. An add card carries a copy of it, as on [05.03](../05-same-is-not-right/03-a-rule-is-a-choice.md). That list is a **version vector**. For each writer, it holds only the highest number seen. For Ana it might say "Ana: 1".

Ben's phone has seen Ana#1. So why not drop the late copy for that reason alone? Because cards do not always arrive in order. Take another day, with one change: this time Cara's phone is offline too.

1. Cara's phone has no signal. Ana's card and Ben's delete card both wait for her.
2. Her signal comes back. Ben's outbox sends the delete card first. It names Ana#1.
3. Cara's phone has not seen Ana#1. The has-seen list says "Ana: 0". The delete card is about a card she does not hold.
4. Then the card "+ milk Ana#1" arrives. If the phone only compares numbers, it adds milk. Her list now differs from the others, and it stays wrong.

Nothing in the rules fixes the order in which cards arrive. A delete can come before its add. The highest number cannot show which cards are still missing. So the phone must keep the record of the deleted id, even for a card it never held. This is why the tombstone exists.

## The other fix: causal delivery

There is another way to stop it. A phone could hold back a card until it has every card that card depends on. This is **causal delivery**.

In the story above, Cara's phone would hold Ben's delete card. It would wait for "+ milk Ana#1". Then the cards always apply in a safe order.

This fix has a price:

- Every card must say which cards it depends on. Each card grows.
- A phone must hold cards in a waiting place. If one card never comes, then every card that depends on it waits too.
- A phone with no signal blocks the phones that wait for it.

Many systems pick the other way. They keep the tombstone and let cards arrive in any order.

## When the grey row can go

### 4. Grey rows pile up, then go <img src="../../assets/badges/hidden-row.svg" height="28" alt="Hidden row">

![Ana, Ben and Cara each confirm: saw all four deletes, nothing older left to send. The four grey rows milk Ana#1, eggs Ben#1, jam Cara#1 and butter Cara#2 go into the trash can. Ben's phone has 0 grey rows.](../../3-the-structures/10-set/pictures/10-deletes-6-cleanup.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Ben's list shows only bread. Behind it, he keeps four grey rows: milk, eggs, jam and butter. Each day, one more delete adds one more grey row. Then all three phones confirm. The four grey rows go into the trash can.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Every delete leaves a tombstone, so the list gets shorter but the data grows. After a year, the tombstones can be far more than the items you see. Each phone shares its has-seen list with the others, and that its outbox holds no older card. Then no late copy of milk Ana#1, eggs Ben#1, jam Cara#1 or butter Cara#2 can still come.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If every phone has seen a delete and sent its older cards, then the grey row of that delete can go.

A delete is **causally stable** when every phone has seen it and no phone still holds an older card in its outbox. Only then can its tombstone go. Taking away the tombstones of stable deletes is **garbage collection**.

If one phone has not confirmed a delete, then only that grey row stays. If a phone stays offline for a week, then the grey rows wait for it. That is the price of cleanup: it needs every phone to answer.

You can walk each frame slowly on [10.10 Deletes and hidden rows](../../3-the-structures/10-set/10-deletes.md). The out-of-order case is walked on [10.13 Edge cases](../../3-the-structures/10-set/13-edge-cases-and-recap.md).

Next: A set needs these rules. Does a counter, a register or a text need its own rules too?

---

[⬅️ Previous: Chapter 07: Deletes leave a mark](README.md) | [📖 Contents](README.md) | [Next ➡️ 01 A delete card and a hidden row are two things](01-two-things.md)
