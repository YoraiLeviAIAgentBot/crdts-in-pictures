> Draft for review: [the ladder organization (option B)](LADDER.md). Not part of the book yet.

# The CRDT book (working title)

A picture book about how apps keep shared data in step when people edit at the same time, even offline.

It is for people who are not engineers, and for juniors. You can read it after a lecture, or on your own.
Each idea is a short story with Ana, Ben and Cara, three people who share one thing on their phones.
"CRDT" is the name of one family of answers. You meet the word on page 05 of chapter 03 (Part 1), or on page 04 of chapter 10 Set if you start there. You do not need it before.
The book teaches the official words of the field, next to its plain words. [Part 0, page 04](0-start-here/04-the-words.md) lists every word and the page that teaches it.

Status: being written.

- Written now: Part 0; Part 1, chapters 01 to 05; chapter 10 (Set), pages 01 to 13.
- Coming: Part 1, chapter 08; Part 2; chapters 11 to 17 of Part 3; Part 4; chapters 19 to 23 of Part 5. Each of these pages says "This page is coming."

## What is inside

![The book in one picture: six parts, each tile is one chapter](assets/cover/what-is-inside.png)

![Inside one structure chapter: the same 13 pages every time](assets/cover/one-structure-chapter.png)

![The picture key: every icon of the book with its name](assets/pictures/icon-legend.svg)

## Three ways to read

In a hurry? Read [the 15-minute path](0-start-here/05-the-15-minute-path.md) first. It tells the whole idea in nine steps, with the official words, in about 15 minutes at speaking speed.
We count at the speed of speech: 150 words a minute, plus 10 seconds for each picture ([how we count](0-start-here/01-how-to-read.md#how-long-it-takes)).

1. **Lecture path.** Read [Part 0](0-start-here/README.md), then pages [01](3-the-structures/10-set/01-the-setup.md) to [08](3-the-structures/10-set/08-when-to-use-each.md) of chapter [10 Set](3-the-structures/10-set/README.md). Then read on to pages [09](3-the-structures/10-set/09-a-server-sets-the-order.md) to [13](3-the-structures/10-set/13-edge-cases-and-recap.md). All 13 pages of chapter 10 are written. About 185 minutes at speaking speed: 37 for Part 0, 96 for pages 01 to 08, 52 for pages 09 to 13.
2. **Full path.** Read front to back, from [Part 0](0-start-here/README.md) to [Part 5](5-choosing/README.md). Written now: Part 0, [Part 1](1-the-idea/README.md) chapters 01 to 07 (06 and 07 as one core page each, plus 03b), chapter 10 Set, and one core page of Part 5. Part 1 chapter 08 comes next. Written part: about 388 minutes at speaking speed.
3. **"I need one structure."** Read [Part 0](0-start-here/README.md), then your one [structure chapter](3-the-structures/README.md). Each structure chapter stands alone. With chapter 10 Set, the one written now: about 187 minutes at speaking speed.

## Contents

- **[Part 0. Start here](0-start-here/README.md)**
  - [01 How to read this book](0-start-here/01-how-to-read.md)
  - [02 Meet Ana, Ben and Cara](0-start-here/02-meet-ana-ben-and-cara.md)
  - [03 The picture key: what each icon and badge means](0-start-here/03-the-picture-key.md)
  - [04 The words: plain word and official term](0-start-here/04-the-words.md)
  - [05 The 15-minute path: the whole idea in nine steps](0-start-here/05-the-15-minute-path.md)
- **[Part 1. The idea](1-the-idea/README.md)**
  - [Chapter 01. What goes wrong without CRDTs](1-the-idea/01-what-goes-wrong/README.md)

    - [01 One list, three phones](1-the-idea/01-what-goes-wrong/01-one-list-three-phones.md)
    - [02 Offline is normal](1-the-idea/01-what-goes-wrong/02-offline-is-normal.md)
    - [03 Two edits, two lists](1-the-idea/01-what-goes-wrong/03-two-edits-two-lists.md)
    - [04 The question, and three demands](1-the-idea/01-what-goes-wrong/04-the-question.md)
    - [05 Recap](1-the-idea/01-what-goes-wrong/05-recap.md)

  - [Chapter 02. Three ways to share an edit](1-the-idea/02-three-ways-to-share/README.md)

    - [01 The option tree](1-the-idea/02-three-ways-to-share/01-the-option-tree.md)
    - [02 Way 1: send the whole list](1-the-idea/02-three-ways-to-share/02-newest-list-wins.md)
    - [03 What a server is](1-the-idea/02-three-ways-to-share/03-what-a-server-is.md)
    - [04 Way 2a: a lock](1-the-idea/02-three-ways-to-share/04-a-lock.md)
    - [05 Way 2b: a server sets the order](1-the-idea/02-three-ways-to-share/05-a-server-sets-the-order.md)
    - [06 Why offline wins](1-the-idea/02-three-ways-to-share/06-why-offline-wins.md)

  - [Chapter 03. Operations and ids: send only the change](1-the-idea/03-deltas-and-ids/README.md)

    - [01 Every action is an operation](1-the-idea/03-deltas-and-ids/01-every-action-is-a-delta.md)
    - [02 The id on every card](1-the-idea/03-deltas-and-ids/02-the-id.md)
    - [03 Apply every card](1-the-idea/03-deltas-and-ids/03-apply-every-card.md)
    - [04 Three tests: another order, through Cara, the same card twice](1-the-idea/03-deltas-and-ids/04-three-tests.md)
    - [05 The promise has a name](1-the-idea/03-deltas-and-ids/05-the-promise-has-a-name.md)

  - [Chapter 04. The clock](1-the-idea/04-the-clock/README.md)

    - [01 A broken version: last to arrive wins](1-the-idea/04-the-clock/01-last-to-arrive.md)
    - [02 A time stamp on each card](1-the-idea/04-the-clock/02-time-stamps.md)
    - [03 When phone clocks are wrong](1-the-idea/04-the-clock/03-wrong-clocks.md)
    - [04 Other clocks](1-the-idea/04-the-clock/04-other-clocks.md)
    - [05 A tie: the same time](1-the-idea/04-the-clock/05-a-tie.md)

  - [Chapter 05. Same is not right](1-the-idea/05-same-is-not-right/README.md)

    - [01 All phones agree on a wrong list](1-the-idea/05-same-is-not-right/01-agree-but-wrong.md)
    - [02 What each person meant](1-the-idea/05-same-is-not-right/02-what-each-meant.md)
    - [03 A rule is a choice](1-the-idea/05-same-is-not-right/03-a-rule-is-a-choice.md)

  - [Chapter 06. Who decides](1-the-idea/06-who-decides/README.md)

    - [01 Seven answers](1-the-idea/06-who-decides/01-seven-answers.md)
    - [02 Code decides at merge](1-the-idea/06-who-decides/02-code-at-merge.md)
    - [03 Code decides when you look](1-the-idea/06-who-decides/03-code-when-you-look.md)
    - [04 A server decides](1-the-idea/06-who-decides/04-a-server.md)
    - [05 A person decides (keep both)](1-the-idea/06-who-decides/05-a-person.md)
    - [06 An AI decides](1-the-idea/06-who-decides/06-an-ai.md)
    - [07 Nobody decides: the clash stays visible](1-the-idea/06-who-decides/07-nobody.md)
    - [08 Agree before the write](1-the-idea/06-who-decides/08-agree-first.md)

  - [Chapter 07. Deletes leave a mark](1-the-idea/07-deletes-leave-a-mark/README.md)

    - [01 A delete card and a hidden row are two things](1-the-idea/07-deletes-leave-a-mark/01-two-things.md)
    - [02 Ben deletes milk](1-the-idea/07-deletes-leave-a-mark/02-ben-deletes-milk.md)
    - [03 A late card arrives](1-the-idea/07-deletes-leave-a-mark/03-a-late-card.md)
    - [04 With and without the grey row](1-the-idea/07-deletes-leave-a-mark/04-with-and-without.md)
    - [05 Grey rows pile up](1-the-idea/07-deletes-leave-a-mark/05-pile-up.md)
    - [06 Cleanup](1-the-idea/07-deletes-leave-a-mark/06-cleanup.md)
    - [07 Recap](1-the-idea/07-deletes-leave-a-mark/07-recap.md)

  - [Chapter 08. Where CRDTs are used, and where teams choose not to](1-the-idea/08-used-and-not-used/README.md)

    - [01 Three approaches teams use](1-the-idea/08-used-and-not-used/01-three-approaches.md)
    - [02 Why some teams say no](1-the-idea/08-used-and-not-used/02-why-some-say-no.md)
    - [03 When you do not need one](1-the-idea/08-used-and-not-used/03-when-you-need-none.md)

- **[Part 2. The map](2-the-map/README.md)**
  - [Chapter 09. Every shape and every rule](2-the-map/09-every-shape-and-rule/README.md)

    - [01 The whole table](2-the-map/09-every-shape-and-rule/01-the-whole-table.md)
    - [02 How to read one row](2-the-map/09-every-shape-and-rule/02-read-a-row.md)
    - [03 How to read one column](2-the-map/09-every-shape-and-rule/03-read-a-column.md)
    - [04 The bands: who settles](2-the-map/09-every-shape-and-rule/04-who-settles.md)
    - [05 The eight rows of this book](2-the-map/09-every-shape-and-rule/05-the-eight-rows.md)
    - [06 The strip outside CRDTs](2-the-map/09-every-shape-and-rule/06-outside-crdts.md)

- **[Part 3. The eight structures](3-the-structures/README.md)**
  - [Chapter 10. Set](3-the-structures/10-set/README.md)

    - [01 The setup](3-the-structures/10-set/01-the-setup.md)
    - [02 All the options](3-the-structures/10-set/02-all-the-options.md)
    - [03 The first ideas](3-the-structures/10-set/03-the-first-ideas.md)
    - [04 Operations and arrival](3-the-structures/10-set/04-deltas-and-arrival.md)
    - [05 The clash](3-the-structures/10-set/05-the-clash.md)
    - [06 Each rule, walked through](3-the-structures/10-set/06-each-rule.md)
    - [07 Side by side](3-the-structures/10-set/07-side-by-side.md)
    - [08 When to use each](3-the-structures/10-set/08-when-to-use-each.md)
    - [09 A server sets the order](3-the-structures/10-set/09-a-server-sets-the-order.md)
    - [10 Deletes and hidden rows](3-the-structures/10-set/10-deletes.md)
    - [11 In real apps](3-the-structures/10-set/11-in-real-apps.md)
    - [12 The market](3-the-structures/10-set/12-the-market.md)
    - [13 Edge cases and recap](3-the-structures/10-set/13-edge-cases-and-recap.md)

  - [Chapter 11. Flag](3-the-structures/11-flag/README.md)

    - [01 The setup](3-the-structures/11-flag/01-the-setup.md)
    - [02 All the options](3-the-structures/11-flag/02-all-the-options.md)
    - [03 The first ideas](3-the-structures/11-flag/03-the-first-ideas.md)
    - [04 Operations and arrival](3-the-structures/11-flag/04-deltas-and-arrival.md)
    - [05 The clash](3-the-structures/11-flag/05-the-clash.md)
    - [06 Each rule, walked through](3-the-structures/11-flag/06-each-rule.md)
    - [07 Side by side](3-the-structures/11-flag/07-side-by-side.md)
    - [08 When to use each](3-the-structures/11-flag/08-when-to-use-each.md)
    - [09 A server sets the order](3-the-structures/11-flag/09-a-server-sets-the-order.md)
    - [10 Deletes and hidden rows](3-the-structures/11-flag/10-deletes.md)
    - [11 In real apps](3-the-structures/11-flag/11-in-real-apps.md)
    - [12 The market](3-the-structures/11-flag/12-the-market.md)
    - [13 Edge cases and recap](3-the-structures/11-flag/13-edge-cases-and-recap.md)

  - [Chapter 12. Register](3-the-structures/12-register/README.md)

    - [01 The setup](3-the-structures/12-register/01-the-setup.md)
    - [02 All the options](3-the-structures/12-register/02-all-the-options.md)
    - [03 The first ideas](3-the-structures/12-register/03-the-first-ideas.md)
    - [04 Operations and arrival](3-the-structures/12-register/04-deltas-and-arrival.md)
    - [05 The clash](3-the-structures/12-register/05-the-clash.md)
    - [06 Each rule, walked through](3-the-structures/12-register/06-each-rule.md)
    - [07 Side by side](3-the-structures/12-register/07-side-by-side.md)
    - [08 When to use each](3-the-structures/12-register/08-when-to-use-each.md)
    - [09 A server sets the order](3-the-structures/12-register/09-a-server-sets-the-order.md)
    - [10 Deletes and hidden rows](3-the-structures/12-register/10-deletes.md)
    - [11 In real apps](3-the-structures/12-register/11-in-real-apps.md)
    - [12 The market](3-the-structures/12-register/12-the-market.md)
    - [13 Edge cases and recap](3-the-structures/12-register/13-edge-cases-and-recap.md)

  - [Chapter 13. Counter](3-the-structures/13-counter/README.md)

    - [01 The setup](3-the-structures/13-counter/01-the-setup.md)
    - [02 All the options](3-the-structures/13-counter/02-all-the-options.md)
    - [03 The first ideas](3-the-structures/13-counter/03-the-first-ideas.md)
    - [04 Operations and arrival](3-the-structures/13-counter/04-deltas-and-arrival.md)
    - [05 The clash](3-the-structures/13-counter/05-the-clash.md)
    - [06 Each rule, walked through](3-the-structures/13-counter/06-each-rule.md)
    - [07 Side by side](3-the-structures/13-counter/07-side-by-side.md)
    - [08 When to use each](3-the-structures/13-counter/08-when-to-use-each.md)
    - [09 A server sets the order](3-the-structures/13-counter/09-a-server-sets-the-order.md)
    - [10 Deletes and hidden rows](3-the-structures/13-counter/10-deletes.md)
    - [11 In real apps](3-the-structures/13-counter/11-in-real-apps.md)
    - [12 The market](3-the-structures/13-counter/12-the-market.md)
    - [13 Edge cases and recap](3-the-structures/13-counter/13-edge-cases-and-recap.md)

  - [Chapter 14. Map](3-the-structures/14-map/README.md)

    - [01 The setup](3-the-structures/14-map/01-the-setup.md)
    - [02 All the options](3-the-structures/14-map/02-all-the-options.md)
    - [03 The first ideas](3-the-structures/14-map/03-the-first-ideas.md)
    - [04 Operations and arrival](3-the-structures/14-map/04-deltas-and-arrival.md)
    - [05 The clash](3-the-structures/14-map/05-the-clash.md)
    - [06 Each rule, walked through](3-the-structures/14-map/06-each-rule.md)
    - [07 Side by side](3-the-structures/14-map/07-side-by-side.md)
    - [08 When to use each](3-the-structures/14-map/08-when-to-use-each.md)
    - [09 A server sets the order](3-the-structures/14-map/09-a-server-sets-the-order.md)
    - [10 Deletes and hidden rows](3-the-structures/14-map/10-deletes.md)
    - [11 In real apps](3-the-structures/14-map/11-in-real-apps.md)
    - [12 The market](3-the-structures/14-map/12-the-market.md)
    - [13 Edge cases and recap](3-the-structures/14-map/13-edge-cases-and-recap.md)

  - [Chapter 15. Text](3-the-structures/15-text/README.md)

    - [01 The setup](3-the-structures/15-text/01-the-setup.md)
    - [02 All the options](3-the-structures/15-text/02-all-the-options.md)
    - [03 The first ideas](3-the-structures/15-text/03-the-first-ideas.md)
    - [04 Operations and arrival](3-the-structures/15-text/04-deltas-and-arrival.md)
    - [05 The clash](3-the-structures/15-text/05-the-clash.md)
    - [06 Each rule, walked through](3-the-structures/15-text/06-each-rule.md)
    - [07 Side by side](3-the-structures/15-text/07-side-by-side.md)
    - [08 When to use each](3-the-structures/15-text/08-when-to-use-each.md)
    - [09 A server sets the order](3-the-structures/15-text/09-a-server-sets-the-order.md)
    - [10 Deletes and hidden rows](3-the-structures/15-text/10-deletes.md)
    - [11 In real apps](3-the-structures/15-text/11-in-real-apps.md)
    - [12 The market](3-the-structures/15-text/12-the-market.md)
    - [13 Edge cases and recap](3-the-structures/15-text/13-edge-cases-and-recap.md)

  - [Chapter 16. Tree](3-the-structures/16-tree/README.md)

    - [01 The setup](3-the-structures/16-tree/01-the-setup.md)
    - [02 All the options](3-the-structures/16-tree/02-all-the-options.md)
    - [03 The first ideas](3-the-structures/16-tree/03-the-first-ideas.md)
    - [04 Operations and arrival](3-the-structures/16-tree/04-deltas-and-arrival.md)
    - [05 The clash](3-the-structures/16-tree/05-the-clash.md)
    - [06 Each rule, walked through](3-the-structures/16-tree/06-each-rule.md)
    - [07 Side by side](3-the-structures/16-tree/07-side-by-side.md)
    - [08 When to use each](3-the-structures/16-tree/08-when-to-use-each.md)
    - [09 A server sets the order](3-the-structures/16-tree/09-a-server-sets-the-order.md)
    - [10 Deletes and hidden rows](3-the-structures/16-tree/10-deletes.md)
    - [11 In real apps](3-the-structures/16-tree/11-in-real-apps.md)
    - [12 The market](3-the-structures/16-tree/12-the-market.md)
    - [13 Edge cases and recap](3-the-structures/16-tree/13-edge-cases-and-recap.md)

  - [Chapter 17. Graph](3-the-structures/17-graph/README.md)

    - [01 The setup](3-the-structures/17-graph/01-the-setup.md)
    - [02 All the options](3-the-structures/17-graph/02-all-the-options.md)
    - [03 The first ideas](3-the-structures/17-graph/03-the-first-ideas.md)
    - [04 Operations and arrival](3-the-structures/17-graph/04-deltas-and-arrival.md)
    - [05 The clash](3-the-structures/17-graph/05-the-clash.md)
    - [06 Each rule, walked through](3-the-structures/17-graph/06-each-rule.md)
    - [07 Side by side](3-the-structures/17-graph/07-side-by-side.md)
    - [08 When to use each](3-the-structures/17-graph/08-when-to-use-each.md)
    - [09 A server sets the order](3-the-structures/17-graph/09-a-server-sets-the-order.md)
    - [10 Deletes and hidden rows](3-the-structures/17-graph/10-deletes.md)
    - [11 In real apps](3-the-structures/17-graph/11-in-real-apps.md)
    - [12 The market](3-the-structures/17-graph/12-the-market.md)
    - [13 Edge cases and recap](3-the-structures/17-graph/13-edge-cases-and-recap.md)

- **[Part 4. More kinds of shared data](4-more-kinds-of-data/README.md)**
  - [Chapter 18. More kinds of shared data, in short](4-more-kinds-of-data/18-more-kinds-of-data/README.md)

    - [01 Append-only log](4-more-kinds-of-data/18-more-kinds-of-data/01-append-only-log.md)
    - [02 Bag (unique set)](4-more-kinds-of-data/18-more-kinds-of-data/02-bag.md)
    - [03 A list of shared objects](4-more-kinds-of-data/18-more-kinds-of-data/03-list-of-shared-objects.md)
    - [04 Movable list](4-more-kinds-of-data/18-more-kinds-of-data/04-movable-list.md)
    - [05 Rich text: bold, links](4-more-kinds-of-data/18-more-kinds-of-data/05-rich-text.md)
    - [06 Block text](4-more-kinds-of-data/18-more-kinds-of-data/06-block-text.md)
    - [07 Spreadsheet grid](4-more-kinds-of-data/18-more-kinds-of-data/07-spreadsheet-grid.md)
    - [08 JSON document](4-more-kinds-of-data/18-more-kinds-of-data/08-json-document.md)
    - [09 Presence](4-more-kinds-of-data/18-more-kinds-of-data/09-presence.md)
    - [10 Cursor position](4-more-kinds-of-data/18-more-kinds-of-data/10-cursor-position.md)
    - [11 Undo and redo](4-more-kinds-of-data/18-more-kinds-of-data/11-undo-and-redo.md)
    - [12 Who may edit (access)](4-more-kinds-of-data/18-more-kinds-of-data/12-who-may-edit.md)
    - [13 Priority queue](4-more-kinds-of-data/18-more-kinds-of-data/13-priority-queue.md)
    - [14 Big files](4-more-kinds-of-data/18-more-kinds-of-data/14-big-files.md)
    - [15 Task slot](4-more-kinds-of-data/18-more-kinds-of-data/15-task-slot.md)
    - [16 One setting for all](4-more-kinds-of-data/18-more-kinds-of-data/16-one-setting-for-all.md)
    - [17 Sorted set, multi-map, places on a map, distinct counts](4-more-kinds-of-data/18-more-kinds-of-data/17-four-small-shapes.md)

- **[Part 5. Choosing](5-choosing/README.md)**
  - [Chapter 19. Outside CRDTs](5-choosing/19-outside-crdts/README.md)

    - [01 Rewriting edits (operational transform)](5-choosing/19-outside-crdts/01-rewriting-edits.md)
    - [02 Agreeing first (consensus)](5-choosing/19-outside-crdts/02-agreeing-first.md)
    - [03 Compare to the last common version (three-way merge)](5-choosing/19-outside-crdts/03-compare-to-the-last-common-version.md)
    - [04 Keep every event (event sourcing)](5-choosing/19-outside-crdts/04-keep-every-event.md)
    - [05 Versions side by side (siblings)](5-choosing/19-outside-crdts/05-versions-side-by-side.md)
    - [06 AI merges](5-choosing/19-outside-crdts/06-ai-merges.md)

  - [Chapter 20. How to choose](5-choosing/20-how-to-choose/README.md)

    - [01 Five questions](5-choosing/20-how-to-choose/01-five-questions.md)
    - [02 The decision list](5-choosing/20-how-to-choose/02-the-decision-list.md)

  - [Chapter 21. Real teams](5-choosing/21-real-teams/README.md)

    - [01 Real teams](5-choosing/21-real-teams/01-twelve-cases.md)

  - [Chapter 22. A worked design](5-choosing/22-a-worked-design/README.md)

    - [01 A worked design](5-choosing/22-a-worked-design/01-a-board-of-nested-cards.md)

  - [Chapter 23. Words](5-choosing/23-words/README.md)

    - [01 Words](5-choosing/23-words/01-all-the-words.md)


## How the book is made

- Each page is Markdown. Each picture is an SVG file, built from a scene file by `tools/build.py`.
- Every icon is one file in [assets/icons](assets/README.md). Change one icon, run the build, and every picture with that icon changes.
- Sources are links at the place where a fact is used.

## Licence

- The text and the pictures are under [Creative Commons Attribution 4.0](LICENSE) (CC BY 4.0). You may copy, change and share them, also for money. Name this book as the source and link to the licence.
- The build tools in [tools/](tools/) are under the [MIT licence](tools/LICENSE).


---

[Next: Part 0: Start here](0-start-here/README.md)
