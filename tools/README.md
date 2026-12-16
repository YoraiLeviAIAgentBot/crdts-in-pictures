# Tools: build and check the book

The tools use Python 3 and its standard library only. Run them from the book's root folder.

| Command | What it does |
|---|---|
| `python3 tools/build.py` | Builds every picture: copies the icons each scene names into the picture, and builds one badge per entry of `assets/badges.json`. |
| `python3 tools/check.py` | Fails if a built picture is missing, older than its scene or its icons, or not what a fresh build gives. Also fails on a broken link, and on a "Seen it? Skip" badge without a summary and a jump link. |
| `python3 -m unittest tools/test_build.py` | Tests the build and the checks. One test changes an icon in a tiny test book and proves the change reaches the picture. |
| `python3 tools/make_scenes.py` | Writes the scene files of the drawn pages from Python (`tools/scenes/`). Run it after you change a scene, then build. A test fails if a scene file differs from what it writes. |
| `python3 tools/make_legend.py` | Writes the scene of the icon legend from `assets/icons.json`. Run it after you add or rename an icon, then build. |

## Why there is a build step

GitHub shows an SVG file as an image. An image may not load other files, so a picture cannot point to a shared icon file.
The build copies each icon into every picture that uses it. One icon file stays the only source.

## How a scene names an icon

```
<use href="#icon-add-wins" x="20" y="40" width="86" height="56"/>
```

The build adds `<symbol id="icon-add-wins">` with the icon's drawing to the picture's `<defs>`.

## Folders

- `checks/`: one file per check. Each has a `problems(root)` function that returns a list of problems.
- `components/`: shared drawing parts in `draw.py`: phone, card, card with a clock, holds box, time line, teal band, badge, frame, title card.
- `scenes/`: one file per part or chapter. Each has `scenes()`, which returns every scene file of its pictures.
