# Chapter 18. More kinds of shared data, in short

[⬅️ Previous: Part 4: More kinds of shared data](../README.md) | [📖 Contents](../README.md) | [Next ➡️ 01 Append-only log](01-append-only-log.md)

Seventeen more kinds of shared data, one short page each: a chat log, a playlist, bold and links in text, a spreadsheet grid, who is online, undo, and more. Each page says if real products ship it or if it is still research.

## Pages

- [01 Append-only log](01-append-only-log.md): Entries are only added, ordered by time (a chat history).
- [02 Bag (unique set)](02-bag.md): Each add has its own id, so two identical items can both stay.
- [03 A list of shared objects](03-list-of-shared-objects.md): Each item is itself a shared object (slides in a deck).
- [04 Movable list](04-movable-list.md): Move an item without delete + add (a playlist).
- [05 Rich text: bold, links](05-rich-text.md): Formatting that survives typing at the edges.
- [06 Block text](06-block-text.md): Paragraphs and headings that split, merge and move (a Notion page).
- [07 Spreadsheet grid](07-spreadsheet-grid.md): Rows and columns are lists; a cell is (row id, column id).
- [08 JSON document](08-json-document.md): Maps and lists inside each other.
- [09 Presence](09-presence.md): Who is online and where their cursor is; short-lived, not history.
- [10 Cursor position](10-cursor-position.md): A place in the text that stays put while others type.
- [11 Undo and redo](11-undo-and-redo.md): Undo only my own changes; with others, undo is a new edit, not a rewind.
- [12 Who may edit (access)](12-who-may-edit.md): Members added and removed; must resist bad actors; open problem.
- [13 Priority queue](13-priority-queue.md): The most urgent item comes out first.
- [14 Big files](14-big-files.md): Stored by reference; never merged inside; last writer wins.
- [15 Task slot](15-task-slot.md): Exactly one person holds a job; needs agreement first.
- [16 One setting for all](16-one-setting-for-all.md): "Scale all shapes" also hits a shape added at that moment.
- [17 Sorted set, multi-map, places on a map, distinct counts](17-four-small-shapes.md): Four shapes in one page, a line each.

---

[⬅️ Previous: Part 4: More kinds of shared data](../README.md) | [📖 Contents](../README.md) | [Next ➡️ 01 Append-only log](01-append-only-log.md)
