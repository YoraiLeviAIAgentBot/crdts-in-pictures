"""Check: a page with the "Seen it? Skip" badge has a one-line summary and a working jump link.

The badge is the picture assets/badges/seen-it-skip.svg next to a heading.
Within the next 3 non-empty lines after the badge there must be a line with a summary (at least 5 words)
and a link to another page of the same chapter that exists.
"""
import os
import re

BADGE = "seen-it-skip.svg"
LINK_RE = re.compile(r"\]\(([^)#\s]+\.md)\)")


def _read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def problems(root):
    out = []
    for d, dirs, files in os.walk(root):
        dirs[:] = [x for x in dirs if x != ".git"]
        for f in files:
            if not f.endswith(".md") or f in ("AGENTS.md",):
                continue
            path = os.path.join(d, f)
            lines = _read(path).splitlines()
            for i, ln in enumerate(lines):
                if BADGE not in ln or ln.lstrip().startswith(("-", "|")):
                    continue
                after = [x for x in lines[i + 1:i + 8] if x.strip()][:3]
                rel = os.path.relpath(path, root)
                if not any(len(re.sub(r"\[.*?\]\(.*?\)", "", x).split()) >= 5 for x in after):
                    out.append(f"{rel}: 'Seen it? Skip' badge without a one-line summary")
                links = [m for x in after for m in LINK_RE.findall(x)]
                if not links:
                    out.append(f"{rel}: 'Seen it? Skip' badge without a jump link")
                for t in links:
                    if not os.path.exists(os.path.join(d, t)):
                        out.append(f"{rel}: 'Seen it? Skip' jump link to a missing page {t}")
    return out
