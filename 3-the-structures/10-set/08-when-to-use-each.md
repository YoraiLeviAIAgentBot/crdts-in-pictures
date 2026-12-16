# 10.08 When to use each

Status: written

![Title card: when to use each. One small scene per rule.](pictures/08-when-to-use-each-0-title.svg)

Each rule keeps a different wish. Here is one small scene per rule, where that wish is the right one.

## Add wins: nobody's item vanishes by accident <img src="../../assets/badges/deltas--add-wins.svg" height="28" alt="Deltas > Add wins">

### 1. Two wishes about milk <img src="../../assets/badges/deltas--add-wins.svg" height="28" alt="Deltas > Add wins">

![At 6:00 Ana is in the shop and wants new milk, so she adds milk. At 7:00 Ben throws the old carton away and deletes milk.](pictures/08-when-to-use-each-add-wins-1-two-wishes.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** At 6:00 Ana is in the shop and wants new milk, so she adds milk. At 7:00 Ben throws the old carton away and deletes milk.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Two cards: "+ milk Ana#2" from Ana, and "delete milk Ana#1" from Ben.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If Ben deletes the old milk, then his card names only the old milk card.

### 2. The endings <img src="../../assets/badges/deltas--add-wins.svg" height="28" alt="Deltas > Add wins">

![Left, add wins: milk stays, and Ana buys milk. Right, if remove won: milk is gone, and nobody buys milk.](pictures/08-when-to-use-each-add-wins-2-the-endings.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Left, add wins: milk stays, and Ana buys milk. Right, if remove won: milk is gone, and nobody buys milk.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Add wins keeps "+ milk Ana#2". Remove wins would remove it too.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If losing an item is the worse mistake, then pick add wins.


## Remove wins: a removal must hold <img src="../../assets/badges/deltas--remove-wins.svg" height="28" alt="Deltas > Remove wins">

A shared list also has a **members list**: the people who may see the list. A members list is a set of people.

### 1. Three members <img src="../../assets/badges/deltas--remove-wins.svg" height="28" alt="Deltas > Remove wins">

![Ana's phone and Ben's phone show the members of the shopping list: Ana, the owner, Ben and Dan.](pictures/08-when-to-use-each-remove-wins-1-members.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Ana's phone and Ben's phone show the members of the shopping list: Ana, the owner, Ben and Dan.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Both phones hold the card that added Dan: "+ Dan Ana#1".

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If a person is in the members list, then that person may see the list.

### 2. The owner removes Dan, at 9:00 <img src="../../assets/badges/deltas--remove-wins.svg" height="28" alt="Deltas > Remove wins">

![Ana, the owner, removes Dan. Dan goes into the trash can. Dan may no longer see the list.](pictures/08-when-to-use-each-remove-wins-2-owner-removes.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Ana, the owner, removes Dan. Dan goes into the trash can. Dan may no longer see the list.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Ana's phone writes a delete card: "remove Dan" at 9:00. It names the card she saw, Ana#1.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If the owner removes a person, then the delete card names the cards the owner saw.

### 3. Ben gives Dan a task, at 9:30 <img src="../../assets/badges/deltas--remove-wins.svg" height="28" alt="Deltas > Remove wins">

![Ben is offline. He still sees Dan in the members list. He gives Dan a task: buy eggs.](pictures/08-when-to-use-each-remove-wins-3-ben-adds-dan.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Ben is offline. He still sees Dan in the members list. He gives Dan a task: buy eggs.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** In this app, a task for Dan also sends a card: "+ Dan Ben#1", at 9:30. It makes sure Dan is a member.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If a person adds Dan again, then the phone makes a new card with a new id.

Ben never saw the removal. So Ana's delete card does not name Ben#1.

### 4. The cards meet <img src="../../assets/badges/deltas--remove-wins.svg" height="28" alt="Deltas > Remove wins">

![Left, remove wins: Dan stays out of the list. Right, if add won: Dan is back in, and he can see the list again.](pictures/08-when-to-use-each-remove-wins-4-cards-meet.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Left, remove wins: Dan stays out of the list. Right, if add won: Dan is back in, and he can see the list again.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Two cards about Dan meet: "remove Dan" and "+ Dan Ben#1". Same person, two answers.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If a removal must hold against people who did not know about it, then pick remove wins.

With add wins, Ben's new card would let Dan back in. Nobody wanted that. It is a leak. Apps use remove wins for access and for private data.


## Last writer wins: the latest decision counts <img src="../../assets/badges/deltas--last-writer-wins.svg" height="28" alt="Deltas > Last writer wins">

### 1. Butter <img src="../../assets/badges/deltas--last-writer-wins.svg" height="28" alt="Deltas > Last writer wins">

![Butter is on the list. At 6:00 Ben, offline, adds butter again. At 7:00 Ana buys butter and deletes it.](pictures/08-when-to-use-each-last-writer-wins-1-butter.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Butter is on the list. At 6:00 Ben, offline, adds butter again. At 7:00 Ana buys butter and deletes it.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Two cards: "+ butter Ben#1" at 6:00 and "delete butter Cara#1" at 7:00. Cara added the old butter card last week.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If two cards touch butter, then last writer wins picks the later one, Ana's at 7:00.

Ana saw only the old card, Cara#1. Her delete card does not name Ben#1.

### 2. The endings <img src="../../assets/badges/deltas--last-writer-wins.svg" height="28" alt="Deltas > Last writer wins">

![Left, last writer wins: butter is gone, because Ana bought it. Right, if add won: butter stays, and someone buys it a second time.](pictures/08-when-to-use-each-last-writer-wins-2-the-endings.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Left, last writer wins: butter is gone, because Ana bought it. Right, if add won: butter stays, and someone buys it a second time.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Last writer wins reads the times. Add wins reads only the ids, so it keeps Ben#1.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If the latest decision is the truest one, then pick last writer wins.

This needs clocks that are right. If Ben's phone clock runs an hour fast, his add looks later and wins. Page [13 Edge cases](13-edge-cases-and-recap.md) shows it.


## Only grows

Pick only grows when nothing may ever be removed, like a log of who joined the list. Page 06 walks it through.

Next: Is there a way with no tie rule at all?

---

[Previous: 07 Side by side](07-side-by-side.md) | [Contents](README.md) | [Next: 09 A server sets the order](09-a-server-sets-the-order.md)
