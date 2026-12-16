"""Check: every stated reading time matches the measured one, within 10 % (or 1 minute).

How a page is measured, at the speed of speech:
- the words a reader reads (navigation lines, "Status:", picture markup and link targets removed),
- plus the words inside the <text> of each content picture (icons and badges are left out),
- plus the alt text of a picture, if the page body does not already hold the same words.
Minutes = words / 150 + pictures * 10 s. A page that says "This page is coming." counts 0.
A section headed "## Check yourself" is extra, and the page says so: it is left out, up to the next "## " heading or "Next:" line.

Where a time is stated:
- A chapter or part README: "About N minutes at speaking speed" = all pages in its folder.
  A README whose folder has pages, all written, must carry this line.
- README.md and 0-start-here/01-how-to-read.md: each line with "minutes at speaking speed"
  names one reading path (PATHS below); the first number on the line is that path's minutes.
"""
import os
import re
import xml.etree.ElementTree as ET

WPM, PIC_S, TOL = 150.0, 10.0, 0.10
WORD = re.compile(r"[A-Za-z0-9][A-Za-z0-9'#\-]*")
PIC_MD = re.compile(r"!\[([^\]]*)\]\(([^)\s]+)[^)]*\)")
IMG = re.compile(r"<img\b[^>]*>", re.I)
SRC, ALT = re.compile(r'src\s*=\s*"([^"]*)"', re.I), re.compile(r'alt\s*=\s*"([^"]*)"', re.I)
SMALL = ("/assets/icons/", "/assets/badges/")
EXTRA = "## Check yourself"
STATED = re.compile(r"(\d+) minutes at speaking speed")
PATH_PAGES = ("README.md", os.path.join("0-start-here", "01-how-to-read.md"))
SET = os.path.join("3-the-structures", "10-set")
PATHS = {  # marker on the line -> folders read, or a single page
    "Lecture path": ["0-start-here", (SET, "0", "1")],
    "Full path": ["*"],
    "I need one structure": ["0-start-here", SET],
    "15-minute path": [os.path.join("0-start-here", "05-the-15-minute-path.md")],
}


def _read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def _words(s):
    return len(WORD.findall(s))


def _svg_words(path):
    try:
        root = ET.parse(path).getroot()
    except (ET.ParseError, OSError):
        return 0
    return sum(_words(" ".join(e.itertext())) for e in root.iter() if e.tag.split("}")[-1] == "text")


def _body(md):
    keep = [ln for ln in md.splitlines() if not ln.strip().startswith(("[⬅️", "Status:")) and ln.strip() != "---"]
    t = IMG.sub(" ", PIC_MD.sub(" ", "\n".join(keep)))
    t = re.sub(r"\]\([^)]*\)", "] ", re.sub(r"<[^>]+>", " ", t))
    return re.sub(r"https?://\S+", " ", t)


def _drop_extra(md):
    """Leave out each "## Check yourself" section: the reader may skip it, so it is not in the stated time."""
    out, skip = [], False
    for ln in md.splitlines():
        if ln.startswith("## ") or ln.startswith("Next:"):
            skip = ln.startswith(EXTRA)
        if not skip:
            out.append(ln)
    return "\n".join(out)


def minutes(path):
    """Minutes to read one page at speech speed."""
    md = _drop_extra(_read(path))
    if re.search(r"^This page is coming\.\s*$", md, re.M):
        return 0.0
    body = _body(md)
    flat = " ".join(WORD.findall(body)).lower()
    pics = [(a, s) for a, s in PIC_MD.findall(md)]
    pics += [((ALT.search(t) or [None, ""])[1], SRC.search(t)[1]) for t in IMG.findall(md) if SRC.search(t)]
    n, pc = _words(body), 0
    for alt, src in pics:
        full = os.path.normpath(os.path.join(os.path.dirname(path), src))
        if any(k in "/" + full.replace(os.sep, "/") for k in SMALL):
            continue
        pc += 1
        n += _svg_words(full) if full.endswith(".svg") else 0
        if alt and " ".join(WORD.findall(alt)).lower() not in flat:
            n += _words(alt)
    return n / WPM + pc * PIC_S / 60


def _pages(root, folder=None, first=("",)):
    """Pages of one folder (not sub-folders), or of the whole book if folder is None. No AGENTS.md, no cover."""
    out = []
    for d, dirs, files in os.walk(root if folder is None else os.path.join(root, folder)):
        dirs[:] = sorted(x for x in dirs if folder is None and not x.startswith(".") and x not in ("pictures", "tools", "assets", "probe"))
        for f in sorted(files):
            rel = os.path.relpath(os.path.join(d, f), root)
            if f.endswith(".md") and f != "AGENTS.md" and rel != "README.md" and f.startswith(first):
                out.append(os.path.join(d, f))
    return out


def path_minutes(root, marker):
    total = 0.0
    for part in PATHS[marker]:
        if part == "*":
            pages = _pages(root)
        elif isinstance(part, tuple):
            pages = _pages(root, part[0], part[1:])
        elif part.endswith(".md"):
            pages = [os.path.join(root, part)]
        else:
            pages = _pages(root, part)
        total += sum(minutes(p) for p in pages)
    return total


def _off(stated, measured):
    return abs(stated - measured) > max(TOL * measured, 1.0)


def problems(root):
    out = []
    for d, dirs, files in os.walk(root):
        dirs[:] = [x for x in dirs if x not in (".git", "pictures", "tools", "assets", "probe")]
        if "README.md" not in files or d == root:
            continue
        rel = os.path.relpath(os.path.join(d, "README.md"), root)
        pages = _pages(root, os.path.relpath(d, root))
        m = STATED.search(_read(os.path.join(d, "README.md")))
        others = [p for p in pages if not p.endswith("README.md")]
        if m is None:
            if others and all(minutes(p) > 0 for p in others):
                out.append(f"{rel}: all pages written, but no line 'About N minutes at speaking speed'")
            continue
        got = sum(minutes(p) for p in pages)
        if _off(int(m.group(1)), got):
            out.append(f"{rel}: says {m.group(1)} minutes, measured {got:.1f}")
    for rel in PATH_PAGES:
        path = os.path.join(root, rel)
        if not os.path.exists(path):
            continue
        for ln in _read(path).splitlines():
            if "minutes at speaking speed" not in ln:
                continue
            marks = [k for k in PATHS if k in ln]
            if len(marks) != 1:
                out.append(f"{rel}: a reading time names {len(marks)} paths, not 1: {ln[:60]}")
                continue
            stated = int(re.search(r"(\d+) minutes", ln).group(1))
            got = path_minutes(root, marks[0])
            if _off(stated, got):
                out.append(f"{rel}: {marks[0]} says {stated} minutes, measured {got:.1f}")
    return out
