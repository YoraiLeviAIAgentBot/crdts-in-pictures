# 03b.00 Send the whole list, and merge, in about 8 minutes

[⬅️ Previous: 03.05 The promise has a name](../03-deltas-and-ids/05-the-promise-has-a-name.md) | [📖 Contents](../README.md) | [Next ➡️ Chapter 04: The clock](../04-the-clock/README.md)

Status: written

About 8 minutes at speaking speed (measured: 8.8).

This page tells way 1b of the option tree in one story. Each phone sends its whole list, and the other phone merges it. You learn the official words on the way: **state-based CRDT**, **join**, the three merge laws (**commutative**, **associative**, **idempotent**) and **delta-state CRDT**.

Ana, Ben and Cara share one shopping list. Each phone keeps its own copy, a **replica**. A phone sends no cards here.

## The story

### 1. Who has what <img src="../../assets/badges/merge-whole.svg" height="28" alt="Merge the whole lists">

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Ana added milk and Ben added eggs, both offline. Ana's phone shows bread and milk. Ben's phone shows bread and eggs. Cara's phone shows only bread. The signal comes back.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Each phone holds its whole list. The whole list of one phone is its **state**.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If a phone shares its list, then it sends its whole state, not only the change.

### 2. The whole lists travel and merge <img src="../../assets/badges/merge-whole.svg" height="28" alt="Merge the whole lists">

![The same three whole lists travel. Now each phone merges them: bread, milk plus bread, eggs plus bread gives bread, milk, eggs. Every phone shows bread, milk and eggs.](../02-three-ways-to-share/pictures/02-newest-list-wins-5-merge.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** All three phones now show bread, milk and eggs. Nothing is lost.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Each phone sent its whole list to the other two. Each phone now holds all three lists. It merges them into one list: "bread, milk, eggs".

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If whole lists meet, then the phone merges them. It keeps every item that is on any list.

The merge of lists is a **set union**. In papers, the merge of two states is a **join**: the smallest state that holds everything of both. This way of sharing is **state-based**.

## The three merge laws

Lists may arrive in any order, or twice. The merge must end the same every time. Three tests show it.

### 3. Law 1: the order does not matter <img src="../../assets/badges/merge-whole.svg" height="28" alt="Merge the whole lists">

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Cara's phone gets Ana's list first and Ben's second. On another day, Ben's comes first. Both days end on bread, milk and eggs.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Cara merges "bread" with "bread, milk", then with "bread, eggs". That gives "bread, milk, eggs". Another day, Ben's list comes first. She merges "bread" with "bread, eggs", then with "bread, milk". That gives "bread, milk, eggs" too.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If two lists are merged in the other order, then the result is the same.

"The order does not matter" has a maths name: the merge is **commutative**.

### 4. Law 2: the grouping does not matter <img src="../../assets/badges/merge-whole.svg" height="28" alt="Merge the whole lists">

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Cara's phone ends on bread, milk and eggs on both days. On day 1 she merges one pair first. On day 2 she merges another pair first.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Day 1: (Ana's + Ben's) + Cara's. Ana's and Ben's give "bread, milk, eggs"; Cara's adds nothing. Day 2: Ana's + (Ben's + Cara's). Ben's and Cara's give "bread, eggs"; Ana's adds milk. Both days end with "bread, milk, eggs".

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If three lists are merged with another pair first, then the result is the same.

"The grouping does not matter" has a maths name: the merge is **associative**.

### 5. Law 3: a list merged twice gives the same result <img src="../../assets/badges/merge-whole.svg" height="28" alt="Merge the whole lists">

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Ana's signal drops and comes back. Her phone sends the whole list again. Ben's screen does not change.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Ben holds "bread, milk, eggs". The copy of Ana's list says "bread, milk". Every item on it is on his list already. The merge adds nothing.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If a list that was merged before comes again, then the result stays the same.

"Twice is the same as once" has a maths name: the merge is **idempotent**. On [03.04](../03-deltas-and-ids/04-three-tests.md) the id of a card made it so. Here the merge itself does it.

### 6. So any order, any repeat, any delay <img src="../../assets/badges/same-on-all.svg" height="28" alt="Same on all phones">

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Ben's phone comes out of a tunnel. An old list from Ana arrives, then Cara's, then Ana's again. All phones end on bread, milk and eggs.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Late lists, repeated lists and lists in another order all give the same state.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If the merge is commutative, associative and idempotent, then every phone that got the same lists holds the same state.

This is the **state-based CRDT**, also called a **CvRDT** (convergent replicated data type). Way 3 on [03.05](../03-deltas-and-ids/05-the-promise-has-a-name.md) sends operations. Here the phones send the state, and the three laws keep the promise of **convergence**. A lost list does no harm: a later whole list holds the earlier items.

## Where it breaks, and what it costs

### 7. A delete comes back <img src="../../assets/badges/merge-whole.svg" height="28" alt="Merge the whole lists">

![Later, Ben buys the milk and deletes it. Ana has no signal, so her list still has milk. Then her signal comes back, and the whole lists merge. Milk is back on Ben's phone. The merge undid his delete.](../02-three-ways-to-share/pictures/02-newest-list-wins-6-delete-comes-back.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Ben deletes milk and it leaves his screen. Then Ana's list arrives. Milk is back on Ben's screen.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Ana's whole list is "bread, milk, eggs". Ben's list is "bread, eggs". The merge gives "bread, milk, eggs". Ben's list only lacks milk. Nothing says that milk was deleted.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If a plain merge keeps every item on any list, then a deleted item comes back while another list still has it.

The fix is a mark for each delete, kept inside the state, for example a hidden row "milk: deleted". This mark is a **tombstone**. The picture above has none, which is why milk comes back. With one list of added items and one list of deleted items, the state is a **2P-Set**. With a mark for each card id, it is an **OR-Set** state. The merge then keeps the marks too. The story is on [07.00 Deletes come back](../07-deletes-leave-a-mark/00-core.md).

### 8. The cost: the whole list travels <img src="../../assets/badges/merge-whole.svg" height="28" alt="Merge the whole lists">

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Ana adds one item to a list of 500. Her phone sends all 500 items.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Ben's phone holds 499 of them already. The state travels in full every time.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If the state is big, then a whole-state message is big, even for one small change.

The fix is the **delta-state CRDT**. Ana's phone sends only the part of the state that changed. This part is a **delta**: here, "milk". The other phone merges it with the same merge as before. The three laws still hold, so a delta can come late, twice or in any order. A delta is a small piece of state, not a card.

Next: What if two changes clash, and which one came first?

---

[⬅️ Previous: 03.05 The promise has a name](../03-deltas-and-ids/05-the-promise-has-a-name.md) | [📖 Contents](../README.md) | [Next ➡️ Chapter 04: The clock](../04-the-clock/README.md)
