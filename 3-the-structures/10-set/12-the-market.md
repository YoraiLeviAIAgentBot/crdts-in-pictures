# 10.12 The market

[⬅️ Previous: 11 In real apps](11-in-real-apps.md) | [📖 Contents](README.md) | [Next ➡️ 13 Edge cases and recap](13-edge-cases-and-recap.md)

Status: written

![Title card: the market. Which products keep a set, which rule each one uses, and how sure we are.](pictures/12-the-market-0-title.svg)

Here are products and libraries that keep a set, like our shopping list. Each row says what the user sees, which rule the product uses, and where we read it.
"How sure" has three values. "Read on the vendor's page" means we opened the maker's own page. "Second-hand" means we did not read it at the source. "Not checked" means we did not look.

| Product or library | What the user sees | Shape and rule | A CRDT? | Source | How sure |
|---|---|---|---|---|---|
| Ditto (sync for apps, also offline) | If the list is an array, an item added offline can vanish. | An array is one value: newest whole value wins. A map keeps both adds. | Yes: "Its built-in CRDT ... semantics" | [Ditto: conflict resolution patterns](https://docs.ditto.live/best-practices/conflict-resolution-patterns) | Read on the vendor's page |
| Redis Active-Active (a database with copies in several places) | An item deleted on one copy and added on another stays. | Set: add wins. "remove can only remove instances it has already seen" | Yes: the page names the copies "CRDB" instances and the set behaviour "OR-Set" | [Redis: sets in Active-Active databases](https://redis.io/docs/latest/operate/rs/databases/active-active/develop/data-types/sets/) | Read on the vendor's page |
| Riak (a database) | Same as Redis: the add stays. | Set: add wins. "If an element is concurrently added and removed, the add will win" | Yes: "Riak Data Types are convergent replicated data types (CRDTs)" | [Riak: data types](https://docs.riak.com/riak/kv/latest/learn/concepts/crdts/index.html) | Read on the vendor's page |
| Riak at bet365 (betting) | Not checked. | Riak's set, named ORSWOT in the talk title | Yes | [Talk: "Using Erlang, Riak and the ORSWOT CRDT at bet365 for Scalability and Performance"](https://www.erlang-factory.com/euc2015/michael-owen) | Second-hand: a talk title and abstract, the talk not watched |
| SoundCloud Roshi (a store for feeds) | A deleted post stays deleted, in any order of arrival. | Last writer wins, per item. Deletes are kept with their time. | Yes: "a LWW-element-set CRDT" | [Roshi on GitHub](https://github.com/soundcloud/roshi) | Read on the project's own page |
| Akka Distributed Data (a toolkit for server programs) | Depends on the type the team picks. | GSet: only grows. ORSet: add wins, "the add will win" | Yes: "The values are Conflict Free Replicated Data Types (CRDTs)" | [Akka: distributed data](https://doc.akka.io/libraries/akka-core/current/typed/distributed-data.html) | Read on the vendor's page |
| Yjs (a library for shared editing) | Depends on what the team builds. | No set type. The shared types are Y.Map, Y.Array, Y.Text and XML types. A team builds a set on one of them. How: not checked. | Yes: "the fastest CRDT implementation" | [Yjs: shared types](https://docs.yjs.dev/api/shared-types), [Yjs docs](https://docs.yjs.dev/) | Read on the vendor's page |
| Automerge (a library for shared documents) | Depends on what the team builds. | No set type. Maps, lists, text and counters. A team builds a set on a map or a list. How: not checked. | Yes: "Automerge is a Conflict-Free Replicated Data Type" | [Automerge: documents](https://automerge.org/docs/reference/documents/), [Automerge: hello](https://automerge.org/docs/hello/) | Read on the vendor's page |

Short names in the table: **OR-Set** and **ORSWOT** are names for an add-wins set. **GSet** is an only-grows set. **LWW** means last writer wins. **CRDB** (conflict-free replicated database) is Redis's name for the whole database, with all its copies. Each copy is a CRDB instance.

What the table shows:

- If a product here has a set type with deletes, then it uses add wins (Redis, Riak and Akka's ORSet) or last writer wins (Roshi).
- If a list is stored as one value, then the newest whole list wins, and items can be lost (Ditto arrays).
- If a store must keep only the latest decision per item, then it uses last writer wins (Roshi).
- If a library has no set type (Yjs, Automerge), then the team picks the rule when it builds the set.

## Alternatives: ways that are not CRDTs

Some teams do not use a CRDT for a shared list. They use one of these ways:

- **A lock** (way 2a, page [03](03-the-first-ideas.md)). A phone asks first and edits only after a yes. There is never a clash, but nobody edits offline.
- **A server sets the order** (way 2b, page [09](09-a-server-sets-the-order.md)). The server numbers the edits. Every phone follows. Offline, an edit waits.
- **Agree first.** A group of servers agrees on one order of writes before a write counts. Raft is one such method. Its page says this. "Typical consensus algorithms make progress when any majority of their servers is available" ([Raft](https://raft.github.io/), read on the project's own page). If most servers are down, then nobody can write.

Which products above also use these ways: not checked.

Next: What can still go wrong?

---

[⬅️ Previous: 11 In real apps](11-in-real-apps.md) | [📖 Contents](README.md) | [Next ➡️ 13 Edge cases and recap](13-edge-cases-and-recap.md)
