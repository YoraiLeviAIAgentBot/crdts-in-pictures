# 06.00 Two cards clash: who decides? In about 12 minutes

[⬅️ Previous: 03 A rule is a choice](../05-same-is-not-right/03-a-rule-is-a-choice.md) | [📖 Contents](README.md) | [Next ➡️ Chapter 07: Deletes leave a mark](../07-deletes-leave-a-mark/README.md)

Status: written

About 12 minutes at speaking speed (measured: 12.4).

This page answers one question. Two cards clash. Who decides which one wins? There are seven answers. Real systems use all seven. You learn five official words on the way: **multi-value register**, **sibling**, **G-Counter**, **consensus** and **quorum**. The first three answers carry the main idea. The other four are "other answers".

Ana, Ben and Cara share one shopping list. Each change is a small card, an **operation**, with an id like Ana#1. Each phone keeps its own copy, a **replica**. A card stays in its writer's outbox until every phone said "got it". Two changes that neither writer had seen are **concurrent**. Their clash is a **conflict** ([04.01](../04-the-clock/01-last-to-arrive.md) names both).

## The one clash we use

Every answer below settles the same clash. You can compare them.

1. Ana adds milk. Her card is "+ milk Ana#1". Ben sees it.
2. Ana also has no signal. She does not know about Ben's delete. At 6:00 she adds milk again: "+ milk Ana#2".
3. Ben has no signal either. At 7:00 he deletes milk. His card is "delete milk Ben#2 (names Ana#1)".
4. The signal comes back. Both cards travel. Ben did not see Ana#2. Ana did not see Ben#2.

Ben wants no milk. Ana wants milk. The phones must pick. Page [05.03](../05-same-is-not-right/03-a-rule-is-a-choice.md) showed three rules on this clash. They are answer 1 here.

## The seven answers

| Answer | Who decides | When | Main or other |
|---|---|---|---|
| 1 | The code, at merge | When the cards meet | Main |
| 2 | The code, when you look | When you open the list | Main |
| 3 | A server | Before the card counts | Main |
| 4 | A person | After the clash is shown | Other |
| 5 | An AI | After the clash is shown | Other |
| 6 | Nobody: the clash stays visible | Never, until someone acts | Other |
| 7 | Most servers, before the write | Before the card counts | Other |

## Answer 1. The code decides at merge <img src="../../assets/badges/deltas--add-wins.svg" height="28" alt="Operations > Add wins"> <img src="../../assets/badges/deltas--remove-wins.svg" height="28" alt="Operations > Remove wins"> <img src="../../assets/badges/deltas--last-writer-wins.svg" height="28" alt="Operations > Last writer wins">

![Three rows, one per rule. Add wins removes milk Ana#1 and keeps milk Ana#2: every phone shows bread, eggs, jam and milk. Remove wins removes both milk cards. Last writer wins removes both, because 7:00 is later. With both, every phone shows bread, eggs and jam.](../05-same-is-not-right/pictures/03-a-rule-is-a-choice-1-three-rules.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Nothing. No clash mark shows. When the signal comes back, the lists change and then all phones show the same list.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Each phone holds the same cards: "+ milk Ana#2" at 6:00 and "delete milk Ben#2 (names Ana#1)" at 7:00. Each phone runs the same rule, and ends on the same list.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If two cards clash, then a fixed rule in the code picks the winner at once, on every phone.

The code can use one of these rules. They are the main three clash rules of the book.

- **Last writer wins** (**LWW**). The later time wins. Ben's delete at 7:00 is later than Ana's add at 6:00. Milk goes. On one value, this is an **LWW register**. It fits a field where the newest value is the right one, like a name. It loses Ana's add. Clocks that are wrong make it pick wrongly ([04.03](../04-the-clock/03-wrong-clocks.md)).
- **Add wins**. A delete removes only the cards it names. It names Ana#1, so Ana#2 stays. Milk stays. This is an **add-wins set**, also **OR-Set**. It fits a list where losing an add is worse than keeping an item.
- **Remove wins**. A delete also removes every add that did not see it. Each add card carries a has-seen list ([05.03](../05-same-is-not-right/03-a-rule-is-a-choice.md)). Ana#2 did not see Ben#2, so it goes. Milk goes. This is a **remove-wins set**. It fits a list where a ghost item is worse than a missing one.

One more rule fits numbers: **merge the values**. Say the list holds a count of cans. Ana adds 2 and Ben adds 3 at the same time. The rule does not pick a winner. It adds them: 5. A counter that only goes up, built this way, is a **G-Counter**. Each phone keeps its own count. A merge takes each phone's highest count, then sums them. So a card that arrives twice is not counted twice. The rule is: If two counts clash, then sum each phone's highest count. This fits a count, never a name.

You can walk each rule frame by frame on [10.06 Each rule, walked through](../../3-the-structures/10-set/06-each-rule.md).

## Answer 2. The code decides when you look <img src="../../assets/badges/deltas--keep-both.svg" height="28" alt="Operations > Keep both">

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** When you open the list, you see one value. You do not see the clash.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send">  **The phones hold and send:** Each phone keeps both clashing cards. Nothing is thrown away at merge. Ana's phone holds "+ milk Ana#2" and Ben's delete. The phone applies a small rule only when you look. It might show the later one.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If two cards clash, then the phone keeps both, and a read rule picks one to show.

Take a value that holds one thing, like "who buys milk". Ana writes Ana. Ben writes Ben. Neither saw the other. A register that keeps both until someone writes again is a **multi-value register**. Each kept value is a **sibling**. The phone shows one sibling by a read rule, for example the lowest id. Others stay stored. Nothing is lost. This fits data where no winner is safe. It costs space, and the read rule is still a choice.

Answer 6 uses the same multi-value register. In both answers the register holds both siblings. The only difference is who shows them. In answer 2, a read rule picks one. In answer 6, the app gets all of them.

## Answer 3. A server decides <img src="../../assets/badges/server-rejects.svg" height="28" alt="Server rejects">

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Ben types a change. A moment later, his change jumps back. Ben's phone shows the server's version.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send">  **The phones hold and send:** Both phones send their card to one server. The server takes the first card to arrive, Ana's, and keeps it. It refuses the second, Ben's. It sends a "no" to Ben's phone. Ben's phone drops his change and shows the server's list. The order of arrival is the rule.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If two cards clash, then the server keeps the first and refuses the second.

This needs a signal. A phone with no signal cannot know the result. It fits a ticket sale: only one buyer gets the last seat. It costs offline work. This is a different server rule from way 2b of [chapter 02](../02-three-ways-to-share/05-a-server-sets-the-order.md). There the server only numbers the changes. Here it also refuses the second one.

## Other answers

### Answer 4. A person decides <img src="../../assets/badges/a-person-decides.svg" height="28" alt="A person decides">

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Milk shows a clash mark: "Ben removed this, Ana added it again." Two buttons: "keep" and "remove".

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send">  **The phones hold and send:** Each phone holds both cards. Ana taps "keep". Her phone makes a new card: "+ milk Ana#3", which has seen both clashing cards. All phones follow it. The clash is gone.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If two cards clash, then the phones show both and ask a person.

It fits a thing that is rare and costly, like two edits of one contract paragraph. It costs a person's time. Until she acts, the phones show the clash. Git does this when two edits of a line clash. It stops and shows both sides with conflict markers, and the person chooses.

### Answer 5. An AI decides

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** The phone shows a choice, with a note: "chosen by a model".

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send">  **The phones hold and send:** A model reads both cards. It writes a new card with its choice. The phones treat this card like a person's card. A different phone might get a different answer, unless one phone runs the model and sends the result.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If two cards clash, then a model reads both and writes a choice, which a person can still change.

An AI can propose a merge. A person should check it. It fits clashes that are many and low in cost.

### Answer 6. Nobody decides: the clash stays visible

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Milk shows twice, or as "milk (two versions)". The list does not hide it.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send">  **The phones hold and send:** Each phone keeps both versions as siblings, and hands them all to the app. Unlike answer 2, no read rule hides one. The app merges them. In the Dynamo paper (2007), the shopping cart works like this: the store returns all clashing versions, and the app merges them as a union. So a removed item can come back. This is from the Dynamo paper, 2007; no link, not checked here. Riak does it when sibling mode is on (allow_mult). Its default is last writer wins. Not checked.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If two cards clash, then every phone shows both until someone writes a new value.

It fits an app that has its own way to merge. It costs the reader of the data: every reader must handle two versions.

### Answer 7. Most servers agree first

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** A short wait before a change counts. With no signal to the servers, you cannot write.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send">  **The phones hold and send:** Five servers hold the list. A card counts when 3 of the 5 say yes. This majority is a **quorum**. Any two groups of 3 out of 5 share at least one server, so two groups cannot agree on different orders. The servers agree on one order, so every phone applies Ana#2 and Ben's delete in the same order. This is **consensus**. It still works if a minority of servers is down.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If most servers agree first, then the shared order settles the clash. But you need most servers up.

This is the way of [5-choosing](../../5-choosing/00-core.md): one shared order, no offline writes. It fits a bank balance.

## What to remember

- Seven answers: the code at merge, the code at read time, a server, a person, an AI, nobody, and most servers before the write.
- The main three are the three clash rules: last writer wins, add wins and remove wins. They need no signal and no person.
- Each answer settles the same clash differently. Ben wants no milk. Ana wants milk. Every answer is a choice.

Next: Some of these answers keep things that were deleted. What does a delete leave behind? (to chapter 07)

## Check yourself

These questions are not part of the 10 minutes. Answer each one, then read the answer.

**Question 1.** On the milk clash, which of the three main rules keeps milk?

Answer: Add wins. Ben's delete names Ana#1 only, so Ana#2 stays.

**Question 2.** What does a multi-value register keep that last writer wins throws away?

Answer: It keeps both clashing values, as siblings.

**Question 3.** Why can a server decide only when there is a signal?

Answer: The server must see the card first. A phone with no signal cannot reach it.

**Question 4.** Answers 2 and 6 both hold two siblings. What is the difference?

Answer: Only who shows them. In answer 2 a read rule picks one. In answer 6 the app gets all of them.

**Question 5.** Ana's phone gets Ben's count of 3 twice. Why does a G-Counter not count 6?

Answer: A merge takes each phone's highest count, then sums. Ben's highest is 3, so it counts once.

**Question 6.** Why can two groups of 3 out of 5 servers not agree on different orders?

Answer: Any two such groups share at least one server. That server cannot say yes to two orders.

**Question 7.** Which answer needs a person, and which needs most servers up?

Answer: Answer 4 needs a person. Answer 7 needs most servers up.

---

[⬅️ Previous: 03 A rule is a choice](../05-same-is-not-right/03-a-rule-is-a-choice.md) | [📖 Contents](README.md) | [Next ➡️ Chapter 07: Deletes leave a mark](../07-deletes-leave-a-mark/README.md)
