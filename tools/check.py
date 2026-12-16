"""Check that every built picture is up to date.

It fails (exit 1) when a built picture:
- is missing,
- is older than its scene file or any icon it uses, or
- differs from what tools/build.py would write now.
It also runs every check in tools/checks/ (each module has a problems(root) function):
- links.py: every relative link and picture in a page exists;
- seen_it_skip.py: a "Seen it? Skip" badge has a summary line and a working jump link;
- reading_time.py: every "N minutes at speaking speed" matches the measured time within 10 %.

Run:  python3 tools/check.py            (from the book's root folder)
      python3 tools/check.py --root DIR (for tests)
Fix:  python3 tools/build.py, then run this again.
Never loosen a check to make it pass. Fix the picture instead.
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build  # noqa: E402
from checks import links, reading_time, seen_it_skip  # noqa: E402

CHECKS = [links, seen_it_skip, reading_time]


def _read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def problems(root):
    out = []
    try:
        jobs = build.plan(root)
    except build.BuildError as e:
        return [f"cannot build: {e}"]
    for path, text, inputs in jobs:
        rel = os.path.relpath(path, root)
        if not os.path.exists(path):
            out.append(f"{rel}: missing (run tools/build.py)")
            continue
        mt = os.path.getmtime(path)
        for i in inputs:
            if os.path.exists(i) and os.path.getmtime(i) > mt:
                out.append(f"{rel}: older than {os.path.relpath(i, root)}")
        if _read(path) != text:
            out.append(f"{rel}: differs from a fresh build (edited by hand, or not rebuilt)")
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description="Check that built pictures are up to date.")
    ap.add_argument("--root", default=build.default_root())
    a = ap.parse_args(argv)
    root = os.path.abspath(a.root)
    found = problems(root)
    for p in found:
        print("STALE", p)
    for c in CHECKS:
        for p in c.problems(root):
            print("FAIL", p)
            found.append(p)
    if found:
        print(f"check failed: {len(found)} problem(s). Stale pictures: run python3 tools/build.py. Other problems: fix the page.")
        return 1
    print("check passed: every built picture is up to date, every link works, every reading time matches")
    return 0


if __name__ == "__main__":
    sys.exit(main())
