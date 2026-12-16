# Components

Shared drawing parts for the scene files, in [draw.py](draw.py): phone, card (a chip), card with a clock, the "holds" box, time line,
the teal band (what the phones hold and send), badge, frame (number + badge), title card, phones side by side, the decision rows.

Each part returns SVG text. Icons are named by id (`#icon-<id>`), never copied, so a change to one icon file reaches every picture.
The scenes in [../scenes/](../scenes/) use these parts. See [../AGENTS.md](../AGENTS.md) for how to add one.
