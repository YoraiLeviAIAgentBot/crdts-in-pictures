# AGENTS.md: how to write anywhere in this book

Read this file before you write or draw anything in this book. Then read the AGENTS.md of the part and of the chapter you work in.
These rules are part of the book. They hold for every page, every picture and every change.

## What the book is

A picture book about CRDTs: how apps keep shared data in step when people edit at the same time, even offline.
It is a set of Markdown pages and SVG pictures. GitHub shows it as a book: numbered parts, numbered chapters, numbered pages.
Each idea is one story with Ana, Ben and Cara, who share one thing on their phones.

## Who reads it

People who are not engineers, and juniors. Many of them heard a lecture first, then read on their own.
They must never have to guess what a word, an icon or a step means.

## The writing rules

1. **Plain words, short sentences.** At most 20 words in a step, at most 25 in a description. One idea per sentence. Active voice. No stacked nouns. No filler, no metaphors.
2. **Every rule is "If ..., then ...".** Example: "If two whole lists meet, then the one with the later time stays and the other is thrown away."
3. **Every step has three layers:** what you see (the screens), what the phones hold and send (the cards), and the rule. Each layer has its own icon: `what-you-see`, `what-phones-send`, `the-rule`.
4. **Every step carries its badge:** the icon and short name of the way or rule it belongs to. Show both levels where there are two: "Deltas > Add wins".
5. **One story per structure. Never mix structures.** Part 1 uses only the shopping list. A structure chapter talks only about its own thing.
6. **One structure per chapter.** Every chapter of one kind has the same pages in the same order. Every structure chapter has the same 13 pages (see [3-the-structures/README.md](3-the-structures/README.md)).
7. **Every rule gets its own example, walked frame by frame,** like the walk-throughs of Part 2 of the shopping-list story: frame 1, who has what; frame 2, the cards travel, with their clocks; frame 3, what each phone does and why, told in words; frame 4, the end state on all phones. Tell it. Never leave it implied. Never squeeze a rule into one dense panel.
8. **Cause and effect sit in the same picture.** Never put an action in one picture and its result in another.
9. **Side by side when two things look alike.** Show both on the same edits, next to each other, and highlight the rows that differ. The reader must never compare in their head.
10. **Every delete is drawn.** The things go into a trash can with their names on them. The picture shows what the person who deleted SAW.
11. **Every part and chapter opens with a title card** in the same template.
12. **Options first, recap after.** The overview of all options comes at the start: each with its icon, one line and a tiny picture of its effect. A recap comes after the rules, before the apps.
13. **Every app scene:** a sketch of the app's screen (no logos), two people, each one's own move, then what both see. A told mapping line comes first: "In this app, ... Ana and Ben are two people using it offline." The scene carries the badge of the rule the app chose.
14. **Sources are links in place.** Put a clickable link right where a fact is used, and say how sure it is: "read on the vendor's page" or "second-hand". No list of sources at the end.
15. **Say "not found" or "not checked"** when that is the truth. Never guess.
16. **Explain, never promise.** Do not write "the smarter way" unless the same step shows why.
17. **The last line names the next question.** Every page ends with "Next: ..." and the question the next page answers, then the footer "⬅️ Previous | 📖 Contents | Next ➡️" (keep the emoji: they make the links easy to spot). The same navigation line also sits right under the page title, so the reader can move from the top too.
18. **No project-internal words.** No names of people who made the book, no task numbers, no file names of drafts, no pointers to private notes, no team slang. Write "the user" or "a team", never a real person, unless a source names them in public.

### One example per rule (before and after)

- Rule 1. Before: "Upon reconnection, replicas exchange state-based payloads to achieve eventual consistency." After: "The signal comes back. Each phone sends its cards. Now all phones show the same list."
- Rule 7. Before: one panel with "add wins: milk stays". After: four frames. Ana has milk; Ben has deleted milk. The cards travel. Ana's phone sees Ben's delete names only Ana#1, so the new Ana#2 stays. Both phones show milk.
- Rule 9. Before: "Ana's list" and "Ben's list" in two pictures, three pages apart. After: one picture, the two lists next to each other, the row "milk" highlighted on both.

## The words we use (one word per thing)

| Say | Never say | Meaning |
|---|---|---|
| delta, a small card | operation, op, payload | only the change |
| id, written Ana#1 | timestamp, dot | who made it, and its number |
| delete card (an envelope) | delete note, remove op | the card that says "delete", sent once |
| grey row, hidden row | tombstone (except once, in small print, after the grey row is understood) | the mark a deleted item leaves in each phone |
| server, one computer in the middle | backend, coordinator | |
| tie rule | merge semantics | the rule that settles a clash |
| copy | replica (except once, in small print) | the data on one phone |

## Pictures

- **Kinds:** a frame strip (the main picture of a walk-through), a single frame, a side-by-side, an option tree, a part card, an app sketch, a badge.
- **Width:** about 900 px, so labels stay readable on a phone.
- **Text:** the story text goes in the Markdown under the picture, not inside the picture. Labels in a picture are short.
- **Alt text:** every picture's alt text is the "what you see" line of that step.
- **Never fold content:** no `<details>` sections. Everything stays open, so the reader can scan and search the page.
- **Animation:** the static frame strip comes first. An animated version may follow, shown open below the strip. Use SMIL or CSS in the SVG, never scripts. About 3 seconds a frame, the frame number visible, a pause on the end state.
- **Names:** `pictures/NN-page-name-step.svg`, for example `05-the-clash-1-who-has-what.svg`.

## Build and check

- Edit the scene file in `pictures/src/`, never the built SVG in `pictures/`. A built file says so in its first line.
- Most scenes are written by Python in `tools/scenes/` (one file per part or chapter), with the parts in `tools/components/draw.py`. For those, change the Python and run `python3 tools/make_scenes.py`. Never edit their scene files by hand.
- Icons are named by id: `<use href="#icon-add-wins" x=".." y=".." width=".." height=".."/>`. The build copies each icon into the picture, because GitHub does not load other files from inside a picture.
- After a change, run:

```
python3 tools/make_scenes.py
python3 tools/build.py
python3 tools/check.py
python3 -m unittest tools/test_build.py
```

- Commit the scene file and the built file together. The check on every push fails if a built file is out of date.
- Never loosen a check to make it pass. Fix the page or the picture instead.
- To add or change an icon, read [assets/AGENTS.md](assets/AGENTS.md).

## Before you say a page is done

- Render every changed picture and look at it. Compare it with the version before. A check that only reads the text is "not checked".
- Ask a fresh reader, who did not make the page, to read it cold. Fix every place where they had to guess.
- A page that is not written says only "This page is coming." Its plan is in the AGENTS.md of its folder, under "Plan for pages not written yet".
- When the page is written, add "Status: written" under its title and take its plan out of that AGENTS.md. Never put a plan or a to-do list on a public page.
