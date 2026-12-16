# AGENTS.md: icons, badges and colours

Read the root [AGENTS.md](../AGENTS.md) first.

## Rules for icons

- One icon = one file in `icons/`. The file name is the icon id: `icons/add-wins.svg` has the id `add-wins`.
- Name an icon after its meaning, in small letters and hyphens: `add-wins`, `tombstone`, `three-people`. Never after its look (`green-circle`).
- One meaning = one icon. Never reuse one icon for two meanings. A clash, a tie-break and a hidden row each have their own icon.
- Draw a new icon on a 48 by 48 grid (`viewBox="0 0 48 48"`).
- In a new icon, use `currentColor` for the main colour, so a badge can colour it.
- Never put text in a new icon. The name goes next to the icon, not inside it.
- Each icon file has this shape. The build reads only the `<g class="icon">` group; the `tile` rectangle is only for viewing the file alone:

```
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48" width="96" height="96" data-tile="light">
<title>Add wins: an add beats a remove</title>
<rect class="tile" x="0" y="0" width="48" height="48" rx="8" fill="#ffffff"/>
<g class="icon"> ... the drawing ... </g>
</svg>
```

- `data-tile="dark"` means the icon is drawn in light colours for a dark tile. `light` means it is drawn for a white tile.
- The icons taken from the lecture do not follow all these rules yet: they use other grid sizes, fixed colours, and some hold a letter or sign (`>`, `f(x)`, `1 < 2`). Redraw one to the rules when you touch it.

## How to add or change an icon

1. Add or edit the file in `icons/`.
2. Add a new icon to [icons.json](icons.json) (id, meaning as "Name: one line", tile, new) and to a group in `tools/make_legend.py`.
3. Run `python3 tools/make_legend.py`, then `python3 tools/build.py`, then `python3 tools/check.py`.
4. Render the legend picture and look at it. Fix anything clipped or too small.
5. Regenerate the table in [README.md](README.md) so it lists the new icon.

## Badges

- Each badge is one entry in [badges.json](badges.json): `id`, `label`, `icon`, `colour`, and `parent` when there are two levels ("Operations > Add wins").
- The badge id is the parent and label in small letters, joined by two hyphens: `deltas--add-wins`.
- The build writes `badges/<id>.svg`. Never edit a file in `badges/` by hand.

## Colours

- Take every colour from [palette.json](palette.json). Ana is always blue, Ben purple, Cara teal.
- A highlighted difference uses the `highlight` colours.
