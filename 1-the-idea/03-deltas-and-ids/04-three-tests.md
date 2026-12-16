# 03.04 Three tests: another order, through Cara, the same card twice

[⬅️ Previous: 03 Apply every card](03-apply-every-card.md) | [📖 Contents](README.md) | [Next ➡️ 05 The promise has a name](05-the-promise-has-a-name.md)

Status: written

![Title card: three tests. Another order, through Cara, the same card twice.](pictures/04-three-tests-0-title.svg)

Real cards travel in odd ways. They come late, by a detour, or twice. Do the phones still agree? Three tests.
Each test replays [page 03](03-apply-every-card.md), with the same two cards. Only the way they travel changes.

### Test 1. Another order <img src="../../assets/badges/deltas.svg" height="28" alt="Operations: send only the change">

![Side by side: Ana's phone applies milk first, then eggs. Ben's phone applies eggs first, then milk. Both show bread, milk and eggs.](pictures/04-three-tests-1-another-order.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Side by side: Ana's phone applies milk first, then eggs. Ben's phone applies eggs first, then milk. Both show bread, milk and eggs.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Both phones hold the same two cards. Only the order they came in differs. Each phone applied its own card first.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If two phones get the same cards in another order, then they show the same list.

"The order does not matter" has a maths name: the cards **commute**. Operations that pass test 1 are **commutative**.

### Test 2. Through Cara <img src="../../assets/badges/deltas.svg" height="28" alt="Operations: send only the change">

This test uses only two states of a phone: it has a signal, or it has no signal. With no signal, a phone cannot send, and nobody can send to it.
Ben's eggs card waits in his outbox until his phone has a signal, and then it travels by the same rules. This test follows only Ana's card, "+ milk Ana#1".

![Ben is still in the tunnel, with no signal. Ana's phone sends her card to Ben and to Cara. It does not reach Ben. It reaches Cara. Cara's phone says "got it", and Ana's phone gets it.](pictures/04-three-tests-2-through-cara-1-cara-gets-it.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Ben is still in the tunnel, with no signal. Ana's phone sends her card to Ben and to Cara. It does not reach Ben. It reaches Cara. Cara's phone says "got it", and Ana's phone gets it.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Ana's outbox keeps "+ milk Ana#1", because Ben has not said "got it". Cara's outbox keeps the card too, as on [page 03](03-apply-every-card.md): Ben has not said "got it" to her either.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If a phone has no signal, then no card reaches it. The card waits in every outbox that holds it.

![Now Ana's phone loses its signal, and Ben's phone gets a signal. Cara's phone sends the card on to Ben. Ben shows bread, milk and eggs. Ben's "got it" reaches Cara. It does not reach Ana, because she has no signal.](pictures/04-three-tests-2-through-cara-2-cara-sends-it-on.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Now Ana's phone loses its signal, and Ben's phone gets a signal. Cara's phone sends the card on to Ben. Ben shows bread, milk and eggs. Ben's "got it" reaches Cara. It does not reach Ana, because she has no signal.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Now Ben holds "+ milk Ana#1". It is the same card, with the same id, whatever way it came. Ben's phone says "got it" for Ana#1. Cara gets it, so the card leaves Cara's outbox. Ana does not get it, so the card stays in Ana's outbox.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If a phone holds a card that another phone has not said "got it" for, then it sends the card on. So a card can come by another way, and the phone shows the same list.

Test 2 is the reliable broadcast of [page 03](03-apply-every-card.md) at work: the card reaches Ben by another way, in the end.

### Test 3. The same card twice <img src="../../assets/badges/deltas.svg" height="28" alt="Operations: send only the change">

![Later, Ana's phone gets a signal again. It never got Ben's "got it" for Ana#1, so the card is still in her outbox. It sends + milk Ana#1 to Ben a second time. Ben's list still shows one milk.](pictures/04-three-tests-3-twice.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Later, Ana's phone gets a signal again. It never got Ben's "got it" for Ana#1, so the card is still in her outbox. It sends "+ milk Ana#1" to Ben a second time. Ben's list still shows one milk.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** The first copy came through Cara. Its id, Ana#1, was an id Ben's phone had not seen yet, so the phone applied it. The second copy has the same id, Ana#1. Ben's phone has seen it already, so it ignores the copy. It says "got it" again, and this time Ana's phone gets it. The card leaves her outbox.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If a card comes twice, then the phone applies it once.

"Twice is the same as once" has a maths name: **idempotent**. Here the id makes it so. The phone applies each id once, and ignores a copy.

This is why every card needs an id: an add card, a change card and a delete card. Without it, Ben's phone could not tell a copy from a second milk. And a "got it" could not say which card it is for.

Next: Is there a name for this promise?

---

[⬅️ Previous: 03 Apply every card](03-apply-every-card.md) | [📖 Contents](README.md) | [Next ➡️ 05 The promise has a name](05-the-promise-has-a-name.md)
