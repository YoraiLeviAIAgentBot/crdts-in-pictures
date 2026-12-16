# 10.07 Side by side

[⬅️ Previous: 06 Each rule, walked through](06-each-rule.md) | [📖 Contents](README.md) | [Next ➡️ 08 When to use each](08-when-to-use-each.md)

Status: written

![Title card: side by side. Two pairs of rules that sound alike, on the same edits.](pictures/07-side-by-side-0-title.svg)

Some rules sound alike. Here each pair runs on the same edits, next to each other.
The amber box marks the row where the endings differ.
After pair 1, way 1b (merge the whole lists) runs on the same edits too.

## Pair 1: newest whole list wins, and last writer wins <img src="../../assets/badges/newest-whole-wins.svg" height="28" alt="Newest whole list wins"> <img src="../../assets/badges/deltas--last-writer-wins.svg" height="28" alt="Operations > Last writer wins">

Both rules say "the later one wins". But one compares whole lists, and the other compares items.

### 1. The same edits <img src="../../assets/badges/newest-whole-wins.svg" height="28" alt="Newest whole list wins">

![Every phone starts with bread, milk and eggs. Offline, Ana adds milk at 6:00, Ben deletes milk at 7:00, Cara adds jam at 8:00.](pictures/07-side-by-side-whole-vs-item-1-the-edits.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Every phone starts with bread, milk and eggs. Offline, Ana adds milk at 6:00, Ben deletes milk at 7:00, Cara adds jam at 8:00.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Three changes, each with its time. Cara's phone also saves her whole list at 8:00.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If two rules run on the same edits, then any difference comes from the rule.

### 2. What travels, and what each phone decides <img src="../../assets/badges/newest-whole-wins.svg" height="28" alt="Newest whole list wins">

![On the left, three whole lists travel. Cara's list, from 8:00, is the newest, so it replaces the other two. On the right, three cards travel. For milk, Ben's 7:00 delete is later than Ana's 6:00 add.](pictures/07-side-by-side-whole-vs-item-2-what-travels.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** On the left, three whole lists travel. Cara's list, from 8:00, is the newest, so it replaces the other two. On the right, three cards travel. For milk, Ben's 7:00 delete is later than Ana's 6:00 add.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Left: one time for each whole list. Right: one time for each item.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If a rule compares whole lists, then one list wins. If it compares items, then each item has its own winner.

### 3. The endings <img src="../../assets/badges/newest-whole-wins.svg" height="28" alt="Newest whole list wins">

![Left: every phone shows bread, milk, eggs and jam. Right: every phone shows bread, eggs and jam. Only the milk row differs.](pictures/07-side-by-side-whole-vs-item-3-the-endings.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Left: every phone shows bread, milk, eggs and jam. Right: every phone shows bread, eggs and jam. Only the milk row differs.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Left: Cara's whole list wins, and Ben's delete is lost. Right: Ben's delete wins for milk, and jam stays.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If one whole list replaces the others, then a change that was not on it is lost.

Why does milk stay on the left? Cara's list still had milk on it. She never saw Ben's delete. Her list replaced his.

## Way 1b on the same edits: merge the whole lists <img src="../../assets/badges/merge-whole.svg" height="28" alt="Merge the whole lists">

Way 1b also sends whole lists. But it throws no list away: it merges them. [Part 1, chapter 02, page 02](../../1-the-idea/02-three-ways-to-share/02-newest-list-wins.md) shows how. What does it do with Ben's delete?

### 1. The whole lists travel, and each phone merges them <img src="../../assets/badges/merge-whole.svg" height="28" alt="Merge the whole lists">

![Each phone sends its whole list. Ana's list is bread, milk, eggs. Ben's list is bread, eggs. Cara's list is bread, milk, eggs, jam. The merge keeps every item on any list. All three phones show bread, milk, eggs and jam. Milk is back on Ben's phone.](pictures/07-side-by-side-merge-whole-1-merge.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Each phone sends its whole list. The merge keeps every item on any list. All three phones show bread, milk, eggs and jam. Milk is back on Ben's phone.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Three whole lists travel. Ana's is "bread, milk, eggs". Ben's is "bread, eggs". Cara's is "bread, milk, eggs, jam". No list says that milk was deleted. Ben's list only lacks milk.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If a plain merge keeps every item on any list, then a deleted item comes back while another list still has it.

Milk is on Ana's list and on Cara's list. Neither of them saw Ben's delete. So the merge keeps milk, and Ben's delete is undone.

### 2. What a merge needs to keep a delete <img src="../../assets/badges/merge-whole.svg" height="28" alt="Merge the whole lists">

![Three lists side by side. Plain merge: milk is back. A grey row per item: milk stays gone. A grey row per card id: milk Ana#1 stays gone, milk Ana#2 stays.](pictures/07-side-by-side-merge-whole-2-what-it-needs.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Three lists side by side. Plain merge: milk is back. A grey row per item: milk stays gone. A grey row per card id: milk Ana#1 stays gone, and milk Ana#2 stays.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** In the middle and on the right, each whole list also holds its grey rows. Ben's list holds the grey row of his delete. The merge keeps every grey row, so the delete reaches every phone.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If each list keeps a grey row for each delete, and the merge keeps every grey row, then a delete stays a delete.

Two textbook sets do this:

- A grey row per item gives a **two-phase set** (**2P-Set**): one list of added items and one list of deleted items. A thing that was deleted can never be added again. Page [13, edge case 2](13-edge-cases-and-recap.md) shows the cost.
- A grey row per card id gives the merged form of the **OR-Set** of page [06](06-each-rule.md). Each item keeps the ids of its adds. Ben's grey row names only Ana#1, so Ana#2 stays. The ending is the same as add wins.

So way 1b can keep deletes. But only with grey rows in the list. A plain merge of items cannot.


## Pair 2: remove wins, and last writer wins <img src="../../assets/badges/deltas--remove-wins.svg" height="28" alt="Operations > Remove wins"> <img src="../../assets/badges/deltas--last-writer-wins.svg" height="28" alt="Operations > Last writer wins">

On page 06, both rules ended the same: milk gone. Now one thing changes. The cards are the same, but Ana makes her card Ana#2 later, at 9:00.

### 1. The same cards, one new time: Ana adds milk last <img src="../../assets/badges/deltas--remove-wins.svg" height="28" alt="Operations > Remove wins">

![Every phone starts with bread, milk and eggs. Offline, Ben deletes milk at 7:00, Cara adds jam at 8:00, Ana adds milk at 9:00.](pictures/07-side-by-side-remove-vs-last-1-the-edits.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Every phone starts with bread, milk and eggs. Offline, Ben deletes milk at 7:00, Cara adds jam at 8:00, Ana adds milk at 9:00.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** The same three cards travel for both rules: "delete milk Ben#2 (names Ana#1)" at 7:00, "+ jam Cara#1" at 8:00, "+ milk Ana#2" at 9:00.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If only the times change, then a rule that reads the times may end differently.

### 2. Each rule decides, and the endings <img src="../../assets/badges/deltas--remove-wins.svg" height="28" alt="Operations > Remove wins">

![Left, remove wins: milk is gone, though Ana added it last. Right, last writer wins: milk stays, because 9:00 is later than 7:00.](pictures/07-side-by-side-remove-vs-last-2-decide-and-end.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Left, remove wins: milk is gone, though Ana added it last. Right, last writer wins: milk stays, because 9:00 is later than 7:00.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Left: the delete removes every milk add whose has-seen list does not include it. Ana's 9:00 card has seen Ana#2 and Ben#1, not Ben#2. Ana was offline. Right: for milk, Ana's 9:00 card wins. Jam stays on both.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If the rule is remove wins, then the time does not matter: only the has-seen list. If it is last writer wins, then the time decides.

The has-seen list is the one of page [06, rule 2](06-each-rule.md): for each writer, the last id the add's writer had seen.


## Recap: every option and its ending <img src="../../assets/badges/all-the-options.svg" height="28" alt="All the options">

All the options of page 02, on the same edits as page 06: Ana adds milk at 6:00, Ben deletes milk at 7:00, Cara adds jam at 8:00.

![Recap: eight options and the ending each one gives on the same edits](pictures/07-side-by-side-recap.svg)

| Option | Ending on our list |
|---|---|
| Newest whole list wins | Cara's whole list wins. Milk stays. Ben's delete is lost. |
| Merge the whole lists | A plain merge keeps milk. Ben's delete is undone. With grey rows in the lists, it ends like a 2P-Set or an OR-Set. |
| A lock | Nobody can edit while offline. There is no clash. |
| A server sets the order | The edits wait for a signal. Milk follows the server's order. |
| Add wins | Milk stays: Ana's new milk. Jam stays. |
| Remove wins | Milk is gone, also Ana's new milk. Jam stays. |
| Last writer wins | Milk is gone: 7:00 is later than 6:00. Jam stays. |
| Only grows | Ben cannot delete. Milk and jam stay. |

All phones agree in every row. But each row keeps a different wish. A team must choose the rule on purpose.

Next: Which rule should I pick?

---

[⬅️ Previous: 06 Each rule, walked through](06-each-rule.md) | [📖 Contents](README.md) | [Next ➡️ 08 When to use each](08-when-to-use-each.md)
