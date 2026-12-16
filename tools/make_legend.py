"""Write the scene file of the icon legend: every icon in assets/icons.json, with its name and one line.

Run:  python3 tools/make_legend.py && python3 tools/build.py
Output: assets/pictures/src/icon-legend.svg (the scene). The build turns it into assets/pictures/icon-legend.svg.
Run it again after you add, remove or rename an icon.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build  # noqa: E402

GROUPS = [
    ("People and things", ["ana", "ben", "cara", "three-people", "phone", "server", "plane", "offline", "weak-signal",
                           "operation-card", "delete-card", "tombstone", "trash", "clock", "clash", "same-on-all",
                           "loop-not-allowed", "set-list", "agree-not-right", "seen-it-skip"]),
    ("The three layers of every step", ["what-you-see", "what-phones-send", "the-rule"]),
    ("Ways and rules", ["newest-whole-wins", "merge-whole", "lock", "last-writer-wins", "add-wins", "remove-wins", "keep-both",
                        "only-grows", "biggest-wins", "adds-up", "bounded", "keeps-intent", "delete-wins", "create-wins",
                        "lowest-id-wins", "app-decides", "person-decides", "server-rejects"]),
    ("The eight structures", ["set", "flag", "register", "counter", "map", "text", "tree", "graph"]),
]
COLS, TW, TH, GAP, X0 = 4, 210, 222, 14, 24
W = X0 * 2 + COLS * TW + (COLS - 1) * GAP


def wrap(s, px, width):
    out, line = [], ""
    for word in s.split():
        t = (line + " " + word).strip()
        if build.text_width(t, px) <= width or not line:
            line = t
        else:
            out.append(line)
            line = word
    return out + ([line] if line else [])


def esc(s):
    return build.esc(s)


def scene(root):
    icons = {d["id"]: d for d in json.loads(build._read(os.path.join(root, "assets", "icons.json")))}
    listed = [i for _, ids in GROUPS for i in ids]
    missing = [i for i in icons if i not in listed]
    unknown = [i for i in listed if i not in icons]
    if missing or unknown:
        raise SystemExit(f"legend groups out of step with icons.json: not placed {missing}, not an icon {unknown}")
    o, y = [], 110
    for title, ids in GROUPS:
        o.append(f'<text x="{X0}" y="{y+26}" font-size="24" font-weight="700" fill="#1f2328">{esc(title)}</text>')
        y += 44
        for k, iid in enumerate(ids):
            d = icons[iid]
            x = X0 + (k % COLS) * (TW + GAP)
            ty = y + (k // COLS) * (TH + GAP)
            vb = build.read_icon(root, iid)[0].split()
            vw, vh = float(vb[2]), float(vb[3])
            s = min(150 / vw, 76 / vh)
            iw, ih = vw * s, vh * s
            bg = "#1f2328" if d["tile"] == "dark" else "#ffffff"
            o.append(f'<rect x="{x}" y="{ty}" width="{TW}" height="{TH}" rx="14" fill="#fff" stroke="#c8ccd2" stroke-width="2"/>')
            o.append(f'<rect x="{x+20}" y="{ty+12}" width="{TW-40}" height="88" rx="10" fill="{bg}" stroke="#c8ccd2" stroke-width="1.5"/>')
            o.append(f'<use href="#icon-{iid}" x="{x+TW/2-iw/2:.1f}" y="{ty+56-ih/2:.1f}" width="{iw:.1f}" height="{ih:.1f}"/>')
            name, _, line = d["meaning"].partition(": ")
            ly = ty + 126
            for t in wrap(name, 17, TW - 24):
                o.append(f'<text x="{x+12}" y="{ly}" font-size="17" font-weight="700" fill="#1f2328">{esc(t)}</text>')
                ly += 21
            for t in wrap(line, 14, TW - 24):
                if ly > ty + TH - 24:
                    raise SystemExit(f"legend tile text does not fit: {iid}")
                o.append(f'<text x="{x+12}" y="{ly}" font-size="14" fill="#555b66">{esc(t)}</text>')
                ly += 18
            o.append(f'<text x="{x+TW-10}" y="{ty+TH-8}" font-size="11" fill="#8a8f98" text-anchor="end">{esc(iid)}</text>')
        y += ((len(ids) + COLS - 1) // COLS) * (TH + GAP) + 20
    H = y + 10
    head = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="{build.FONT}">'
            f'<title>The icons of the book, each with its name</title>'
            f'<rect width="{W}" height="{H}" fill="#f4f5f7"/>'
            f'<text x="{X0}" y="52" font-size="34" font-weight="700" fill="#1f2328">The icons and what they mean</text>'
            f'<text x="{X0}" y="84" font-size="18" fill="#555b66">The small grey word under each tile is the icon\'s file name.</text>')
    return head + "".join(o) + "</svg>\n"


def main():
    root = build.default_root()
    out = os.path.join(root, "assets", "pictures", "src", "icon-legend.svg")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(scene(root))
    print("wrote", os.path.relpath(out, root))


if __name__ == "__main__":
    main()
