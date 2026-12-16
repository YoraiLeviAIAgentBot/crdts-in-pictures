"""Check: every relative link and picture in a Markdown page points to a file that exists."""
import os
import re

LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)\)|<img [^>]*src=\"([^\"]+)\"")
SKIP_DIRS = {".git", "node_modules", "__pycache__"}


def _read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def problems(root):
    out = []
    for d, dirs, files in os.walk(root):
        dirs[:] = [x for x in dirs if x not in SKIP_DIRS]
        for f in files:
            if not f.endswith(".md"):
                continue
            path = os.path.join(d, f)
            text = _read(path)
            text = re.sub(r"```.*?```", "", text, flags=re.S)  # code blocks are examples, not links
            for m in LINK_RE.finditer(text):
                target = m.group(1) or m.group(2)
                if re.match(r"^[a-z]+:", target) or target.startswith("#"):
                    continue
                target = target.split("#", 1)[0]
                if not os.path.exists(os.path.normpath(os.path.join(d, target))):
                    out.append(f"{os.path.relpath(path, root)}: broken link to {target}")
    return out
