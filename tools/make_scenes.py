"""Write the scene files of the drawn pages from Python.

The scenes live in tools/scenes/<part or chapter>.py. Each module has scenes(), which returns
{path from the book root: scene SVG text}. The drawing parts are in tools/components/draw.py.
This script writes each scene into its pictures/src/ folder. tools/build.py then copies the icons in.

Run:  python3 tools/make_scenes.py && python3 tools/build.py   (from the book's root folder)
Change a scene in the Python file, never in pictures/src/ by hand: the test fails if they differ.
Standard library only.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build  # noqa: E402
from scenes import part0, set10, set10b, part1, part1b, path15  # noqa: E402

MODULES = [part0, set10, set10b, part1, part1b, path15]


def all_scenes():
    out = {}
    for m in MODULES:
        out.update(m.scenes())
    return out


def write(root):
    """Write every scene whose text changed. Returns (written, unchanged)."""
    w = s = 0
    for rel, text in all_scenes().items():
        path = os.path.join(root, rel)
        if os.path.exists(path) and build._read(path) == text:
            s += 1
            continue
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
        w += 1
    return w, s


if __name__ == "__main__":
    w, s = write(build.default_root())
    print(f"wrote {w} scene(s), {s} already up to date")
