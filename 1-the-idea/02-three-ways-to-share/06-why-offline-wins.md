# 02.06 Why offline wins

[⬅️ Previous: 05 Way 2b: a server sets the order](05-a-server-sets-the-order.md) | [📖 Contents](README.md) | [Next ➡️ Chapter 03: Operations and ids: send only the change](../03-deltas-and-ids/README.md)

Status: written

![Title card: why offline wins. People edit with no signal. The phones must cope.](pictures/06-why-offline-wins-0-title.svg)

Three ways, three results. Before we pick, look at where people use their phones.

## Phones are offline often <img src="../../assets/badges/offline-is-normal.svg" height="28" alt="Offline is normal">

![Three tiles: on a plane, hours with no signal; in a tunnel or a lift, minutes with no signal; on a weak signal, every answer comes late.](pictures/06-why-offline-wins-1-offline-is-normal.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Three tiles: on a plane, hours with no signal. In a tunnel or a lift, minutes with no signal. On a weak signal, every answer comes late.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** In each case, the changes wait in the outbox. They go out later, all at once.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If people edit with no signal, then a phone must edit first and combine the changes later.

"Edit first, combine later" has a name in the field: **optimistic replication**.

## The three ways, side by side

| Way | Can Ana edit on the plane? | Are Ana's milk and Ben's eggs both kept? | Does a delete stay deleted? | Is anyone in charge? |
|---|---|---|---|---|
| <img src="../../assets/badges/newest-whole-wins.svg" height="24" alt="Newest whole list wins"> 1a Newest whole list wins | ✅ yes | ❌ no, milk is lost | ❌ not if a newer list still has the item | ✅ nobody |
| <img src="../../assets/badges/merge-whole.svg" height="24" alt="Merge the whole lists"> 1b Merge the whole lists | ✅ yes | ✅ yes | ❌ not with a plain merge: the item comes back | ✅ nobody |
| <img src="../../assets/badges/lock.svg" height="24" alt="A lock"> 2a A lock | ❌ no, she waits | ✅ yes | ✅ yes | ❌ the server |
| <img src="../../assets/badges/server-order.svg" height="24" alt="A server sets the order"> 2b A server sets the order | ✅ yes | ✅ yes | ✅ yes | ❌ the server |
| <img src="../../assets/badges/deltas.svg" height="24" alt="Operations"> 3 Operations | ✅ yes | ✅ yes | ✅ yes, if each phone keeps a hidden row for it: the delete travels as its own card | ✅ nobody |

Way 1a loses milk. Ways 2a and 2b need the server.
Way 1b keeps every add, but a plain merge undoes a delete ([page 02](02-newest-list-wins.md), frame 6). It needs a hidden row for each delete in every list.
Way 3 has a ✅ in every column. It also sends less, so many apps use it. The rest of this book follows way 3. The next chapter shows how it works, step by step.
Way 3 also needs a hidden row for each delete. Cards can arrive late and out of order, even a delete before its add. So each phone must remember which ids were deleted. [Chapter 10, page 10](../../3-the-structures/10-set/10-deletes.md) shows it.

Next: Way 1b loses deletes and sends the whole list. Way 3 sends less and keeps deletes. How does it work?

---

[⬅️ Previous: 05 Way 2b: a server sets the order](05-a-server-sets-the-order.md) | [📖 Contents](README.md) | [Next ➡️ Chapter 03: Operations and ids: send only the change](../03-deltas-and-ids/README.md)
