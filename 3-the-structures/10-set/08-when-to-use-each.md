# 10.08 When to use each

[⬅️ Previous: 07 Side by side](07-side-by-side.md) | [📖 Contents](README.md) | [Next ➡️ 09 A server sets the order](09-a-server-sets-the-order.md)

Status: written

![Title card: when to use each. One small scene per rule.](pictures/08-when-to-use-each-0-title.svg)

Each rule keeps a different wish. Here is one small scene per rule, where that wish is the right one.
The first scene is the clash of page 05. The other scenes are new days on the same list. The ids keep counting, so each id names one card only.

## Add wins: nobody's item vanishes by accident <img src="../../assets/badges/deltas--add-wins.svg" height="28" alt="Operations > Add wins">

### 1. Two wishes about milk <img src="../../assets/badges/deltas--add-wins.svg" height="28" alt="Operations > Add wins">

![At 6:00 Ana plans a cake and needs more milk, so she adds milk again. At 7:00 Ben buys the milk he saw, Ana#1, and deletes milk.](pictures/08-when-to-use-each-add-wins-1-two-wishes.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** The clash of page 05. At 6:00 Ana plans a cake and needs more milk, so she adds milk again. At 7:00 Ben buys the milk he saw, Ana#1, and deletes milk.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Two cards: "+ milk Ana#2" from Ana, and "delete milk Ben#2 (names Ana#1)" from Ben.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If Ben deletes the milk he bought, then his card names only that milk card, Ana#1.

### 2. The endings <img src="../../assets/badges/deltas--add-wins.svg" height="28" alt="Operations > Add wins">

![Left, add wins: milk stays, and someone buys milk for the cake. Right, if remove won: milk is gone, and nobody buys milk for the cake.](pictures/08-when-to-use-each-add-wins-2-the-endings.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Left, add wins: milk stays, and someone buys milk for the cake. Right, if remove won: milk is gone, and nobody buys milk for the cake.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Add wins removes only Ana#1, the milk Ben bought, and keeps "+ milk Ana#2". Remove wins would remove Ana#2 too.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If losing an item is the worse mistake, then pick add wins.


## Remove wins: a delete must hold <img src="../../assets/badges/deltas--remove-wins.svg" height="28" alt="Operations > Remove wins">

A shared list also has a **members list**: the people who may see the list. A members list is a set of people.

### 1. Four members <img src="../../assets/badges/deltas--remove-wins.svg" height="28" alt="Operations > Remove wins">

![Ana's phone and Ben's phone show the members of the shopping list: Ana, the owner, Ben, Cara and Dan.](pictures/08-when-to-use-each-remove-wins-1-members.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Ana's phone and Ben's phone show the members of the shopping list: Ana, the owner, Ben, Cara and Dan.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Ana, Ben and Cara were members from the start. Both phones hold the card that added Dan: "+ Dan Ana#3". It is Ana's third card.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If a person is in the members list, then that person may see the list.

### 2. The owner deletes Dan, at 9:00 <img src="../../assets/badges/deltas--remove-wins.svg" height="28" alt="Operations > Remove wins">

![Ana, the owner, deletes Dan. Dan goes into the trash can. Dan may no longer see the list.](pictures/08-when-to-use-each-remove-wins-2-owner-removes.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Ana, the owner, deletes Dan. Dan goes into the trash can. Dan may no longer see the list.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Ana's phone writes a delete card: "delete Dan Ana#4 (names Ana#3)" at 9:00. Its own id is Ana#4, her fourth card. It names the card she saw, Ana#3.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If the owner deletes a person, then the delete card names the cards the owner saw.

### 3. Ben gives Dan a task, at 9:30 <img src="../../assets/badges/deltas--remove-wins.svg" height="28" alt="Operations > Remove wins">

![Ben is offline. He still sees Dan in the members list. He gives Dan a task: buy eggs.](pictures/08-when-to-use-each-remove-wins-3-ben-adds-dan.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Ben is offline. He still sees Dan in the members list. He gives Dan a task: buy eggs.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** In this app, a task for Dan also sends a card: "+ Dan Ben#3", at 9:30. It makes sure Dan is a member.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If a person adds Dan again, then the phone makes a new card with a new id.

Ben never saw the delete. So Ana's delete card does not name Ben#3.

### 4. The cards meet <img src="../../assets/badges/deltas--remove-wins.svg" height="28" alt="Operations > Remove wins">

![Left, remove wins: Dan stays out of the list. Right, if add won: Dan is back in, and he can see the list again.](pictures/08-when-to-use-each-remove-wins-4-cards-meet.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Left, remove wins: Dan stays out of the list. Right, if add won: Dan is back in, and he can see the list again.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Two cards about Dan meet: "delete Dan Ana#4 (names Ana#3)" and "+ Dan Ben#3". Same person, two answers.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If a delete must hold against people who did not know about it, then pick remove wins.

With add wins, Ben's new card would let Dan back in. Nobody wanted that. It is a leak. Apps use remove wins for access and for private data.
Last writer wins would let Dan back in too: Ben's card at 9:30 is later than the delete at 9:00.


## Last writer wins: the latest decision counts <img src="../../assets/badges/deltas--last-writer-wins.svg" height="28" alt="Operations > Last writer wins">

### 1. Butter <img src="../../assets/badges/deltas--last-writer-wins.svg" height="28" alt="Operations > Last writer wins">

![Butter is on the list. At 6:00 Ben, offline, adds butter again. At 7:00 Ana buys butter and deletes it.](pictures/08-when-to-use-each-last-writer-wins-1-butter.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Butter is on the list. At 6:00 Ben, offline, adds butter again. At 7:00 Ana buys butter and deletes it.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Two cards: "+ butter Ben#4" at 6:00 and "delete butter Ana#5 (names Cara#2)" at 7:00. Cara added the old butter card the day before. It was her second card, Cara#2, after her jam. Ana's delete card is her fifth card, Ana#5.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If two cards touch butter, then last writer wins picks the later one, Ana's at 7:00.

Ana saw only the old card, Cara#2. Her delete card does not name Ben#4.

### 2. The endings <img src="../../assets/badges/deltas--last-writer-wins.svg" height="28" alt="Operations > Last writer wins">

![Left, last writer wins: butter is gone, because Ana bought it. Right, if add won: butter stays, and someone buys it a second time.](pictures/08-when-to-use-each-last-writer-wins-2-the-endings.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Left, last writer wins: butter is gone, because Ana bought it. Right, if add won: butter stays, and someone buys it a second time.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Last writer wins reads the times. Add wins reads only the ids, so it keeps Ben#4.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If the latest decision is the truest one, then pick last writer wins.

This needs clocks that are right. If Ben's phone clock runs two hours fast, his add says 8:00 and wins. Page [13 Edge cases](13-edge-cases-and-recap.md) shows it.


## Only grows

Pick only grows when nothing may ever be removed, like a log of who joined the list. Page 06 walks it through.

Next: Is there a way with no clash rule at all?

---

[⬅️ Previous: 07 Side by side](07-side-by-side.md) | [📖 Contents](README.md) | [Next ➡️ 09 A server sets the order](09-a-server-sets-the-order.md)
