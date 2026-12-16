# 03.04 Three tests: another order, through Cara, the same card twice

[⬅️ Previous: 03 Apply every card](03-apply-every-card.md) | [📖 Contents](README.md) | [Next ➡️ 05 The promise has a name](05-the-promise-has-a-name.md)

Status: written

![Title card: three tests. Another order, through Cara, the same card twice.](pictures/04-three-tests-0-title.svg)

Real cards travel in odd ways. They come late, by a detour, or twice. Do the phones still agree? Three tests.
Each test replays [page 03](03-apply-every-card.md), with the same two cards. Only the way they travel changes.

### Test 1. Another order <img src="../../assets/badges/deltas.svg" height="28" alt="Deltas: send only the change">

![Side by side: Ana's phone applies milk first, then eggs. Ben's phone applies eggs first, then milk. Both show bread, milk and eggs.](pictures/04-three-tests-1-another-order.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Side by side: Ana's phone applies milk first, then eggs. Ben's phone applies eggs first, then milk. Both show bread, milk and eggs.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Both phones hold the same two cards. Only the order they came in differs. Each phone applied its own card first.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If two phones get the same cards in another order, then they show the same list.

### Test 2. Through Cara <img src="../../assets/badges/deltas.svg" height="28" alt="Deltas: send only the change">

![Ana's phone sends her card to Ben and to Cara at the same time. Ben's signal is weak at that moment, so the card does not reach him. It reaches Cara. A moment later, Cara's phone passes it on to Ben. Ben shows bread, milk and eggs.](pictures/04-three-tests-2-through-cara.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Ana's phone sends her card to Ben and to Cara at the same time. Ben's signal is weak at that moment, so the card does not reach him. It reaches Cara. A moment later, Cara's phone passes it on to Ben. Ben shows bread, milk and eggs.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Ben holds "+ milk Ana#1". It is the same card, with the same id, whatever way it came.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If a card comes by another way, then the phone shows the same list.

### Test 3. The same card twice <img src="../../assets/badges/deltas.svg" height="28" alt="Deltas: send only the change">

![Later, Ben's signal is good again, and Ana's phone tries him again. Her phone does not know Cara passed the card on. It sends + milk Ana#1 to Ben a second time. Ben's list still shows one milk.](pictures/04-three-tests-3-twice.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Later, Ben's signal is good again, and Ana's phone tries him again. Her phone does not know Cara passed the card on. It sends "+ milk Ana#1" to Ben a second time. Ben's list still shows one milk.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** The first copy came through Cara. Its id, Ana#1, was an id Ben's phone had not seen yet, so the phone applied it. The second copy has the same id, Ana#1. Ben's phone has seen it already, so it ignores the copy.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If a card comes twice, then the phone applies it once.

This is why every card that adds an item needs an id. Without it, Ben's phone could not tell a copy from a second milk.

Next: Is there a name for this promise?

---

[⬅️ Previous: 03 Apply every card](03-apply-every-card.md) | [📖 Contents](README.md) | [Next ➡️ 05 The promise has a name](05-the-promise-has-a-name.md)
