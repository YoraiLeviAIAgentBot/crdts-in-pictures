# 05.03 A rule is a choice

[⬅️ Previous: 02 What each person meant](02-what-each-meant.md) | [📖 Contents](README.md) | [Next ➡️ Chapter 06: Who decides](../06-who-decides/README.md)

Status: written

![Title card: a rule is a choice. The same clash, three rules. Each rule picks an ending.](pictures/03-a-rule-is-a-choice-0-title.svg)

A rule cannot read minds. But a team can pick a rule that keeps the wish it cares about most.
Here are three rules on the same three cards from page 01. Each rule is walked frame by frame in [chapter 10, page 06](../../3-the-structures/10-set/06-each-rule.md).

## What each rule does, and its end <img src="../../assets/badges/deltas--add-wins.svg" height="28" alt="Operations > Add wins"> <img src="../../assets/badges/deltas--remove-wins.svg" height="28" alt="Operations > Remove wins"> <img src="../../assets/badges/deltas--last-writer-wins.svg" height="28" alt="Operations > Last writer wins">

![Three rows, one per rule. Add wins removes milk Ana#1 and keeps milk Ana#2: every phone shows bread, eggs, jam and milk. Remove wins removes both milk cards: Ana#2 has seen Ana#2 and Ben#1, not Ben's delete Ben#2. Last writer wins removes both, because 7:00 is later. With both, every phone shows bread, eggs and jam.](pictures/03-a-rule-is-a-choice-1-three-rules.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Three rows, one per rule. Each row shows what happens to the two milk cards, and the list on every phone. Jam stays in all three. An amber box marks the milk row, the only row that differs.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Every phone holds the same three cards: "+ milk Ana#2" at 6:00, "delete milk Ben#2 (names Ana#1)" at 7:00, "+ jam Cara#1" at 8:00.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If every phone uses the same rule, then every phone ends on the same list.

- **Add wins** reads the delete card word for word. It removes only Ana#1, the milk Ben saw. Ana#2 stays. Milk stays.
- **Remove wins** reads the delete card as "no milk". It removes the milk card it names. It also removes every milk add made without knowing about the delete. Milk goes.
- **Last writer wins** compares the times for milk. Ben's delete at 7:00 is later than Ana's add at 6:00. Milk goes.

How does remove wins know that Ana did not know? Each add card carries a **has seen** list. It holds, for each writer, the last id the writer's phone had seen. This is the **version vector** of [chapter 04, page 04](../04-the-clock/04-other-clocks.md).
"+ milk Ana#2" has seen Ana#2 and Ben#1: Ben's cards up to Ben#1. Ben's delete is Ben#2, so it is not on the list.
The rule: If an add of the same item has a has-seen list that includes the delete, then that add stays. Else the delete removes it too. Adds of other items are not touched. Here the delete removes Ana#2.

Each rule has a name in papers and libraries:

- A set with add wins is an **add-wins set**, also called an **OR-Set** (observed-remove set): a delete removes only the adds it has seen.
- A set with remove wins is a **remove-wins set**.
- Last writer wins on one value is an **LWW register**. On a set, item by item, it is an **LWW element set**.

## The three endings, side by side <img src="../../assets/badges/deltas--add-wins.svg" height="28" alt="Operations > Add wins"> <img src="../../assets/badges/deltas--remove-wins.svg" height="28" alt="Operations > Remove wins"> <img src="../../assets/badges/deltas--last-writer-wins.svg" height="28" alt="Operations > Last writer wins">

![Three lists side by side, one per rule. Add wins: bread, eggs, jam, milk. Remove wins: bread, eggs, jam. Last writer wins: bread, eggs, jam. The milk row is marked on all three.](pictures/03-a-rule-is-a-choice-2-three-endings.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Three lists side by side, one per rule. Add wins shows bread, eggs, jam and milk. Remove wins and last writer wins show bread, eggs and jam. The milk row is marked on all three.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Under add wins, every phone keeps "+ milk Ana#2". Under the other two rules, no phone keeps a milk card.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If a team picks a rule, then it picks which wish wins when two cards clash.

A clash rule is what papers call a **conflict resolution rule**. It is not the tie-break of [04.05](../04-the-clock/05-a-tie.md): a tie-break only orders two cards with the same count. They say a set has "add-wins semantics" when its rule is add wins.

The phones will agree whatever the rule. That part is solved. Which ending is right is not a question for the phones. It is a choice the team makes, on purpose, before anyone types.

Here, remove wins and last writer wins end the same. On other edits they differ: [chapter 10, page 07](../../3-the-structures/10-set/07-side-by-side.md) shows a case where Ana adds milk last.

Next: Who makes that choice, and when?

---

[⬅️ Previous: 02 What each person meant](02-what-each-meant.md) | [📖 Contents](README.md) | [Next ➡️ Chapter 06: Who decides](../06-who-decides/README.md)
