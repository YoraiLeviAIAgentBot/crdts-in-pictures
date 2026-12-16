# Probe: what GitHub really draws

This folder tests the picture techniques of the book before the first chapter is written.
It is not part of the book. Delete it, or keep it as a test page, once every item below is checked on GitHub.

Status: built and looked at in a local browser only. Not checked on GitHub yet.

## The test picture

It holds two icons copied in by the build, a font fallback, and a 3-frame animation (SMIL, 12 seconds a loop).

![Probe: two icons, a font test line, and three frames that change every 3 seconds](pictures/probe.svg)

## A badge in a heading <img src="../assets/badges/deltas--add-wins.svg" height="28" alt="Deltas > Add wins">

The badge above is its own picture file, shown next to the heading.

## The animation, folded

<details>
<summary>Watch it move</summary>

![The same three frames, inside a folded section](pictures/probe.svg)

</details>

## What to check once the book is on GitHub

Check each item on a laptop and on a phone, in light mode and in dark mode. Write the result and a screenshot next to each item.

| # | Check | How to see it | Result |
|---|---|---|---|
| 1 | The two icons show inside the picture (not blank). | Open this page on GitHub. | not checked |
| 2 | The animation runs: frames 1, 2, 3 change about every 3 seconds. | Watch the picture for 12 seconds. | not checked |
| 3 | The animation also runs inside the folded section. | Open "Watch it move". | not checked |
| 4 | The badge shows next to the heading, at about the text height. | Look at the heading "A badge in a heading". | not checked |
| 5 | The text in the picture uses a plain sans font, and the signs ✓ and → show. | Look at the font test line. | not checked |
| 6 | With "reduce motion" on, the picture shows frame 3 and does not move. | Turn on reduced motion in the system settings, then reload. | not checked |
| 7 | In dark mode the picture keeps its light background and stays readable. | Switch GitHub to dark mode. | not checked |
| 8 | The picture opens on its own (click it), and the icons still show. | Click the picture. | not checked |
| 9 | Built pictures are folded in a diff ("generated file"). | Open a commit that changes `pictures/probe.svg`. | not checked |
| 10 | The check workflow runs and passes on a push. | Open the Actions tab. | not checked |

Not tested here: a font packed into the picture as a data link. No font subset tool is in the standard library; test it in a later probe if the fallback in item 5 is not good enough.

---

[Contents](../README.md)
