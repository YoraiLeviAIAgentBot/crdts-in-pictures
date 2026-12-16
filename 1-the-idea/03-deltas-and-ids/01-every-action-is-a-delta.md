# 03.01 Every action is a delta

[⬅️ Previous: Chapter 03: Deltas and ids: send only the change](README.md) | [📖 Contents](README.md) | [Next ➡️ 02 The id on every card](02-the-id.md)

Status: written

![Title card: every action is a delta. A delta is a small card. It holds only the change.](pictures/01-every-action-is-a-delta-0-title.svg)

Way 1 sent the whole list, and milk was lost. Way 3 sends less: only what the person did.

## Four actions, four cards <img src="../../assets/badges/deltas.svg" height="28" alt="Deltas: send only the change">

![Ana taps add milk. Ben taps add eggs. Later, Ben sees milk and taps the trash can. Cara taps add jam. Each action makes one small card.](pictures/01-every-action-is-a-delta-1-four-cards.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Ana taps add milk. Ben taps add eggs. Later, Ben sees milk and taps the trash can. Cara taps add jam. Each action makes one small card.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Four cards: "+ milk Ana#1", "+ eggs Ben#1", "delete milk Ben#2 (names Ana#1)" and "+ jam Cara#1". The delete goes out as a **delete card** ✉️, an envelope. Like every card, it has its own id. It is Ben's second card, so its id is Ben#2. It also names the card it removes, Ana#1.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If a person acts, then the phone writes one small card with only that change.

🃏 A **delta** is only the change. Add, delete and change (for example, a new name for an item) are all deltas. No card holds the whole list.

The four actions happen at different times, not at once. Ben adds eggs first. He deletes milk later, after he sees it.
The part "Ana#1", "Ben#1", "Ben#2" or "Cara#1" on each card is its **id**. The next page explains it.

A delete leaves a mark behind on each phone. [Chapter 07](../07-deletes-leave-a-mark/README.md) comes back to this.

Next: How does a phone tell two cards apart?

---

[⬅️ Previous: Chapter 03: Deltas and ids: send only the change](README.md) | [📖 Contents](README.md) | [Next ➡️ 02 The id on every card](02-the-id.md)
