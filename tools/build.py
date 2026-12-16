"""Build every picture of the book.

What it does:
1. Reads each scene file `<folder>/pictures/src/NAME.svg`.
2. Finds the icons it names, written as `<use href="#icon-ID" .../>`.
3. Copies each named icon from `assets/icons/ID.svg` into the picture's own `<defs>`.
4. Writes the built picture to `<folder>/pictures/NAME.svg`.
5. Builds one small badge picture per entry of `assets/badges.json` into `assets/badges/`.

Why: GitHub shows an SVG as an image, and an image may not load other files.
So every built picture must carry its icons inside itself.
Change one icon file, run this script, and every picture that uses the icon changes.

Run:  python3 tools/build.py            (from the book's root folder)
      python3 tools/build.py --root DIR (for tests)
Standard library only.
"""
import argparse
import json
import os
import re
import sys
import xml.dom.minidom

FONT = "DejaVu Sans, Verdana, Arial, sans-serif"
USE_RE = re.compile(r'(?:xlink:)?href="#icon-([a-z0-9-]+)"')
VIEWBOX_RE = re.compile(r'<svg\b[^>]*\bviewBox="([^"]+)"')
OPEN_SVG_RE = re.compile(r"<svg\b[^>]*>")
SKIP_DIRS = {".git", "node_modules", "__pycache__"}


class BuildError(Exception):
    pass


def _read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def default_root():
    return os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def icon_path(root, iid):
    return os.path.join(root, "assets", "icons", iid + ".svg")


def read_icon(root, iid):
    """Return (viewBox, drawing) of one icon file. The background tile (class="tile") is left out."""
    path = icon_path(root, iid)
    if not os.path.exists(path):
        raise BuildError(f"unknown icon '{iid}': no file assets/icons/{iid}.svg")
    text = _read(path)
    m = VIEWBOX_RE.search(text)
    if not m:
        raise BuildError(f"icon '{iid}' has no viewBox")
    start = text.find('<g class="icon">')
    end = text.rfind("</g>")
    if start < 0 or end < start:
        raise BuildError(f"icon '{iid}' has no <g class=\"icon\"> group")
    return m.group(1), text[start + len('<g class="icon">'):end]


def icons_used(scene_text):
    seen = []
    for iid in USE_RE.findall(scene_text):
        if iid not in seen:
            seen.append(iid)
    return seen


def inline_icons(root, scene_text, src_label):
    """Return the built picture text: the scene with its icons copied into <defs>."""
    ids = icons_used(scene_text)
    symbols = []
    for iid in ids:
        vb, body = read_icon(root, iid)
        symbols.append(f'<symbol id="icon-{iid}" viewBox="{vb}"><g font-family="{FONT}">{body}</g></symbol>')
    m = OPEN_SVG_RE.search(scene_text)
    if not m:
        raise BuildError(f"{src_label}: no <svg> tag")
    defs = "<defs>" + "".join(symbols) + "</defs>" if symbols else ""
    safe = src_label.replace("--", "- -")  # "--" is not allowed inside an XML comment
    head = f"<!-- Built from {safe}. Do not edit. Edit the scene file, then run: python3 tools/build.py -->\n"
    out = head + scene_text[:m.end()] + defs + scene_text[m.end():]
    try:
        xml.dom.minidom.parseString(out.encode("utf-8"))
    except Exception as e:  # a broken file shows as a broken image on GitHub
        raise BuildError(f"{src_label}: the built picture is not well-formed XML ({e})")
    return out


def find_scenes(root):
    """Yield (scene path, built path, label) for every pictures/src/*.svg in the book."""
    for d, dirs, files in os.walk(root):
        dirs[:] = sorted(x for x in dirs if x not in SKIP_DIRS)
        if os.path.basename(d) == "src" and os.path.basename(os.path.dirname(d)) == "pictures":
            for f in sorted(files):
                if f.endswith(".svg"):
                    yield os.path.join(d, f), os.path.join(os.path.dirname(d), f), "pictures/src/" + f


def text_width(s, px):
    narrow = set("iljtf.,:;'!|()[]I ")
    return sum((0.40 if c in narrow else (0.80 if c.isupper() or c in "mwMW#=+<>" else 0.70)) * px for c in s)


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def badge_scene(b):
    label = (b["parent"] + " > " + b["label"]) if b.get("parent") else b["label"]
    w = round(text_width(label, 22) + 82)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="46" viewBox="0 0 {w} 46" font-family="{FONT}">'
            f'<title>{esc(label)}</title>'
            f'<rect x="2" y="2" width="{w-4}" height="42" rx="12" fill="#1f2328" stroke="{b["colour"]}" stroke-width="4"/>'
            f'<use href="#icon-{b["icon"]}" x="8" y="5" width="54" height="36"/>'
            f'<text x="68" y="31" font-size="22" font-weight="700" fill="#fff">{esc(label)}</text></svg>\n')


def plan(root):
    """Return a list of jobs: (built path, built text, list of input paths)."""
    jobs = []
    for src, out, label in find_scenes(root):
        text = _read(src)
        built = inline_icons(root, text, label)
        jobs.append((out, built, [src] + [icon_path(root, i) for i in icons_used(text)]))
    bj = os.path.join(root, "assets", "badges.json")
    if os.path.exists(bj):
        for b in json.loads(_read(bj)):
            scene = badge_scene(b)
            built = inline_icons(root, scene, "assets/badges.json, badge " + b["id"])
            jobs.append((os.path.join(root, "assets", "badges", b["id"] + ".svg"), built, [bj, icon_path(root, b["icon"])]))
    return jobs


def build(root):
    """Write every built picture whose text changed. Returns (written, unchanged) counts."""
    written = same = 0
    for out, text, inputs in plan(root):
        old = _read(out) if os.path.exists(out) else None
        if old == text:
            same += 1
            # same text, but a fresh git checkout can leave it with an older time: mark it as fresh
            newest = max((os.path.getmtime(i) for i in inputs if os.path.exists(i)), default=0)
            if os.path.getmtime(out) < newest:
                os.utime(out)
            continue
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(text)
        written += 1
    return written, same


def main(argv=None):
    ap = argparse.ArgumentParser(description="Build the book's pictures and badges.")
    ap.add_argument("--root", default=default_root())
    a = ap.parse_args(argv)
    try:
        w, s = build(os.path.abspath(a.root))
    except BuildError as e:
        print("build failed:", e, file=sys.stderr)
        return 2
    print(f"built {w} picture(s), {s} already up to date")
    return 0


if __name__ == "__main__":
    sys.exit(main())
