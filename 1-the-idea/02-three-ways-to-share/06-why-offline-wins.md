# 02.06 Why offline wins

[⬅️ Previous: 05 Way 2b: a server sets the order](05-a-server-sets-the-order.md) | [📖 Contents](README.md) | [Next ➡️ Chapter 03: Deltas and ids: send only the change](../03-deltas-and-ids/README.md)

Status: written

![Title card: why offline wins. People edit with no signal. The phones must cope.](pictures/06-why-offline-wins-0-title.svg)

Three ways, three results. Before we pick, look at where people use their phones.

## Phones are offline often <img src="../../assets/badges/offline-is-normal.svg" height="28" alt="Offline is normal">

![Three tiles: on a plane, hours with no signal; in a tunnel or a lift, minutes with no signal; on a weak signal, every answer comes late.](pictures/06-why-offline-wins-1-offline-is-normal.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Three tiles: on a plane, hours with no signal. In a tunnel or a lift, minutes with no signal. On a weak signal, every answer comes late.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** In each case, the changes wait in the outbox. They go out later, all at once.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If people edit with no signal, then a phone must edit first and combine the changes later.

## The three ways, side by side

| Way | Can Ana edit on the plane? | Are Ana's milk and Ben's eggs both kept? | Is anyone in charge? |
|---|---|---|---|
| <img src="../../assets/badges/newest-whole-wins.svg" height="24" alt="Newest whole list wins"> 1 Newest whole list wins | ✅ yes | ❌ no, milk is lost | ✅ nobody |
| <img src="../../assets/badges/lock.svg" height="24" alt="A lock"> 2a A lock | ❌ no, she waits | ✅ yes | ❌ the server |
| <img src="../../assets/badges/server-order.svg" height="24" alt="A server sets the order"> 2b A server sets the order | ✅ yes, but nobody sees it until she lands | ✅ yes | ❌ the server |
| <img src="../../assets/badges/deltas.svg" height="24" alt="Deltas"> 3 Deltas | ✅ yes | ✅ yes | ✅ nobody |

No way so far meets all three demands. Way 1 loses milk. Ways 2a and 2b need the server.
Way 3 has a ✅ in every column. The next chapter shows how it works, step by step.

Next: How do phones combine changes without losing any?

---

[⬅️ Previous: 05 Way 2b: a server sets the order](05-a-server-sets-the-order.md) | [📖 Contents](README.md) | [Next ➡️ Chapter 03: Deltas and ids: send only the change](../03-deltas-and-ids/README.md)
