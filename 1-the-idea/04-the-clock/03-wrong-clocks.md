# 04.03 When phone clocks are wrong

[⬅️ Previous: 02 A time stamp on each card](02-time-stamps.md) | [📖 Contents](README.md) | [Next ➡️ 04 Other clocks](04-other-clocks.md)

Status: written

![Title card: when phone clocks are wrong. A phone clock can run fast or slow.](pictures/03-wrong-clocks-0-title.svg)

Last writer wins trusts the clock on each phone. A phone clock is a **wall clock**: it shows the time of day. It can run fast or slow.
We replay the same two edits with two changes, on a different day, so the times differ from the last page. Ben deletes first, at 6:30, and Ana adds after him, at 7:00. And Ben's phone clock runs one hour fast.

### 1. A fast clock <img src="../../assets/badges/deltas--last-writer-wins.svg" height="28" alt="Operations > Last writer wins">

![The real time is 6:30. Ben's phone clock shows 7:30. Ben deletes milk at 6:30. Ana adds milk again at 7:00, and her clock is right.](pictures/03-wrong-clocks-1-a-fast-clock.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** The real time is 6:30. Ben's phone clock shows 7:30. Ben deletes milk at 6:30. Ana adds milk again at 7:00, and her clock is right.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Ben's card says "delete milk Ben#2 (names Ana#1)" at 7:30. Ana's card says "+ milk Ana#2" at 7:00. Both phones are offline, so the cards wait in their outboxes.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If a phone clock is wrong, then the time on its cards is wrong too.

Ana did not see Ben's delete. Her phone was offline. She still saw milk, and she needed more for the cake.

### 2. Two orders <img src="../../assets/badges/deltas--last-writer-wins.svg" height="28" alt="Operations > Last writer wins">

![Two time lines. What really happened: Ben at 6:30, then Ana at 7:00. What the cards say: Ana at 7:00, then Ben at 7:30.](pictures/03-wrong-clocks-2-two-orders.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Two time lines. What really happened: Ben at 6:30, then Ana at 7:00. What the cards say: Ana at 7:00, then Ben at 7:30.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** The cards travel to every phone. They carry only the times their phones wrote: 7:00 for Ana, 7:30 for Ben.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If phones compare times, then they can compare only the times on the cards. They never see the real time.

### 3. Each phone decides <img src="../../assets/badges/deltas--last-writer-wins.svg" height="28" alt="Operations > Last writer wins">

![On every phone, Ben's delete at 7:30 beats Ana's add at 7:00. Milk goes.](pictures/03-wrong-clocks-3-each-phone-decides.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** On every phone, Ben's delete at 7:30 beats Ana's add at 7:00. Milk goes.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Ben's card wins with 7:30, but the edit was really at 6:30. Ana's card loses with 7:00, but it was really the later edit.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If two cards touch one item, then the later time on the card decides, even when that time is wrong.

### 4. The same list, the wrong edit <img src="../../assets/badges/deltas--last-writer-wins.svg" height="28" alt="Operations > Last writer wins">

![All phones show bread and eggs. They agree. But by the real time, Ana added milk after Ben's delete. So her milk should stay. It is gone.](pictures/03-wrong-clocks-4-the-end.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** All phones show bread and eggs. They agree. But by the real time, Ana added milk after Ben's delete. So her milk should stay. It is gone.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Every phone keeps "delete milk Ben#2 (names Ana#1)" at 7:30 as the winner for milk.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If a phone clock runs fast, then its cards win when they should not.

The phones still agree. They agree on the wrong card. A wall clock can lie.

If Ben's clock ran slow instead, his cards would get times that are too early. A delete he made after Ana's add would then lose.
Real phones set their clocks over the network, but a clock can still be off. One database that uses last writer wins says this in its own guide: its "correctness does depend on these clocks", so you must keep them in step ([Apache Cassandra: Dynamo](https://cassandra.apache.org/doc/latest/cassandra/architecture/dynamo.html), read on the vendor's page).

Next: Is there a clock that cannot lie?

---

[⬅️ Previous: 02 A time stamp on each card](02-time-stamps.md) | [📖 Contents](README.md) | [Next ➡️ 04 Other clocks](04-other-clocks.md)
