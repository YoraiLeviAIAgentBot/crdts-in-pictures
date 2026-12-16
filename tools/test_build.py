"""Tests for tools/build.py and tools/check.py.

Run:  python3 -m unittest tools/test_build.py   (from the book's root folder)
Each test builds a tiny book in a fresh temporary folder, so the real book is never changed,
except test_real_book_is_up_to_date, which only reads the real book.
"""
import json
import os
import sys
import tempfile
import time
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build  # noqa: E402
import check  # noqa: E402

ICON = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 10 10" data-tile="light">\n'
        '<title>t</title>\n<rect class="tile" x="0" y="0" width="10" height="10" fill="#fff"/>\n'
        '<g class="icon"><circle cx="5" cy="5" r="4" fill="{colour}"/></g>\n</svg>\n')
SCENE = ('<svg xmlns="http://www.w3.org/2000/svg" width="40" height="20" viewBox="0 0 40 20">'
         '<use href="#icon-dot" x="0" y="0" width="20" height="20"/>'
         '<use href="#icon-dot" x="20" y="0" width="20" height="20"/></svg>\n')


class TinyBook(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix="crdt-book-test-")
        self.root = self.tmp.name
        os.makedirs(os.path.join(self.root, "assets", "icons"))
        os.makedirs(os.path.join(self.root, "ch", "pictures", "src"))
        self.icon = os.path.join(self.root, "assets", "icons", "dot.svg")
        self.scene = os.path.join(self.root, "ch", "pictures", "src", "two-dots.svg")
        self.built = os.path.join(self.root, "ch", "pictures", "two-dots.svg")
        self.write(self.icon, ICON.format(colour="#2f9e44"))
        self.write(self.scene, SCENE)

    def tearDown(self):
        self.tmp.cleanup()  # only the fresh temporary folder made in setUp

    def write(self, path, text):
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)

    def later(self, path):
        """Make `path` newer than every built picture, as a real edit after the last build would be."""
        now = time.time()
        os.utime(path, (now, now))
        for d, _, files in os.walk(self.root):
            for f in files:
                p = os.path.join(d, f)
                if p != path and os.path.basename(d) in ("pictures", "badges"):
                    os.utime(p, (now - 10, now - 10))

    def read(self, path):
        with open(path, encoding="utf-8") as f:
            return f.read()

    def test_build_inlines_the_icon_once(self):
        build.build(self.root)
        out = self.read(self.built)
        self.assertIn('<symbol id="icon-dot" viewBox="0 0 10 10">', out)
        self.assertEqual(out.count('<symbol id="icon-dot"'), 1)
        self.assertIn('fill="#2f9e44"', out)
        self.assertNotIn('class="tile"', out)
        self.assertTrue(out.startswith("<!-- Built from pictures/src/two-dots.svg. Do not edit."))
        self.assertNotIn("assets/icons", out.split("-->", 1)[1])  # no link to another file

    def test_icon_change_reaches_the_picture(self):
        build.build(self.root)
        self.assertEqual(check.problems(self.root), [])
        self.write(self.icon, ICON.format(colour="#c0392b"))
        self.later(self.icon)
        found = check.problems(self.root)
        self.assertTrue(any("older than assets/icons/dot.svg" in p for p in found), found)
        self.assertTrue(any("differs from a fresh build" in p for p in found), found)
        build.build(self.root)
        out = self.read(self.built)
        self.assertIn('fill="#c0392b"', out)
        self.assertNotIn('fill="#2f9e44"', out)
        self.assertEqual(check.problems(self.root), [])

    def test_scene_change_is_caught(self):
        build.build(self.root)
        self.write(self.scene, SCENE.replace('width="40"', 'width="44"'))
        self.later(self.scene)
        self.assertTrue(any("older than ch/pictures/src/two-dots.svg" in p for p in check.problems(self.root)))

    def test_hand_edit_of_built_picture_is_caught(self):
        build.build(self.root)
        self.write(self.built, self.read(self.built).replace("#2f9e44", "#000000"))
        self.assertTrue(any("differs from a fresh build" in p for p in check.problems(self.root)))

    def test_missing_built_picture_is_caught(self):
        self.assertTrue(any("missing" in p for p in check.problems(self.root)))
        self.assertEqual(check.main(["--root", self.root]), 1)

    def test_unknown_icon_fails_the_build(self):
        self.write(self.scene, SCENE.replace("#icon-dot", "#icon-nope"))
        with self.assertRaises(build.BuildError):
            build.build(self.root)
        self.assertEqual(build.main(["--root", self.root]), 2)

    def test_broken_xml_fails_the_build(self):
        self.write(self.scene, SCENE.replace("</svg>", "<g></svg>"))
        with self.assertRaises(build.BuildError):
            build.build(self.root)

    def test_old_time_with_same_text_is_refreshed(self):
        build.build(self.root)
        os.utime(self.built, (1, 1))  # as a fresh checkout may leave it
        build.build(self.root)
        self.assertEqual(check.problems(self.root), [])

    def test_badge_gets_its_icon(self):
        self.write(os.path.join(self.root, "assets", "badges.json"),
                   json.dumps([{"id": "deltas--dot", "label": "Dot", "parent": "Deltas", "icon": "dot", "colour": "#2f9e44"}]))
        build.build(self.root)
        out = self.read(os.path.join(self.root, "assets", "badges", "deltas--dot.svg"))
        self.assertIn('<symbol id="icon-dot"', out)
        self.assertIn("Deltas &gt; Dot", out)
        self.assertNotIn("--", out.split("-->", 1)[0][4:])  # a badge id with "--" must not break the comment
        self.write(self.icon, ICON.format(colour="#7c3aed"))
        self.later(self.icon)
        self.assertTrue(check.problems(self.root))
        build.build(self.root)
        self.assertIn("#7c3aed", self.read(os.path.join(self.root, "assets", "badges", "deltas--dot.svg")))


class OtherChecks(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix="crdt-book-test-")
        self.root = self.tmp.name
        os.makedirs(os.path.join(self.root, "ch"))

    def tearDown(self):
        self.tmp.cleanup()  # only the fresh temporary folder made in setUp

    def page(self, name, text):
        with open(os.path.join(self.root, "ch", name), "w", encoding="utf-8") as f:
            f.write(text)

    def test_broken_link_is_caught(self):
        from checks import links
        self.page("01-a.md", "[b](02-b.md) and ![pic](pictures/x.svg)")
        self.assertEqual(len(links.problems(self.root)), 2)
        self.page("02-b.md", "[a](01-a.md) [web](https://example.org)")
        self.assertEqual(len(links.problems(self.root)), 1)

    def test_seen_it_skip_needs_summary_and_link(self):
        from checks import seen_it_skip
        badge = '## 04 Deltas <img src="../assets/badges/seen-it-skip.svg" height="28" alt="Seen it? Skip">\n\n'
        self.page("04-d.md", badge + "Skip.\n")
        found = seen_it_skip.problems(self.root)
        self.assertTrue(any("summary" in p for p in found) and any("jump link" in p for p in found), found)
        self.page("04-d.md", badge + "Same as in every chapter: each tick is a delta with an id. [Skip to 05 The clash](05-c.md)\n")
        self.assertTrue(any("missing page" in p for p in seen_it_skip.problems(self.root)))
        self.page("05-c.md", "x")
        self.assertEqual(seen_it_skip.problems(self.root), [])

    def test_reading_time_is_measured_and_checked(self):
        from checks import reading_time
        self.page("01-a.md", " ".join(["word"] * 300) + "\n")  # 2 minutes at 150 words a minute
        self.page("02-b.md", "This page is coming.\n")  # counts zero
        self.assertAlmostEqual(reading_time.minutes(os.path.join(self.root, "ch", "01-a.md")), 2.0)
        self.page("README.md", "# Ch\n")
        self.assertFalse(any("no line" in p for p in reading_time.problems(self.root)))  # a page is coming
        self.page("02-b.md", "two words\n")
        self.assertTrue(any("no line" in p for p in reading_time.problems(self.root)))
        self.page("README.md", "# Ch\n\nAbout 9 minutes at speaking speed.\n")
        self.assertTrue(any("says 9 minutes" in p for p in reading_time.problems(self.root)))
        self.page("README.md", "# Ch\n\nAbout 2 minutes at speaking speed.\n")
        self.assertEqual(reading_time.problems(self.root), [])

    def test_reading_time_leaves_out_check_yourself(self):
        from checks import reading_time
        words = " ".join(["word"] * 150)
        self.page("01-a.md", words + "\n\n## Check yourself\n\n" + words + "\n\nNext: more?\n")  # 1 minute, not 2
        self.assertAlmostEqual(reading_time.minutes(os.path.join(self.root, "ch", "01-a.md")), 1.0 + 2 / 150)
        self.page("01-a.md", words + "\n\n## Check yourself\n\n" + words + "\n\n## After\n\n" + words + "\n")
        self.assertAlmostEqual(reading_time.minutes(os.path.join(self.root, "ch", "01-a.md")), 2.0 + 1 / 150)


class RealBook(unittest.TestCase):
    def test_real_book_is_up_to_date(self):
        self.assertEqual(check.problems(build.default_root()), [])

    def test_real_book_links_work(self):
        from checks import links, seen_it_skip
        self.assertEqual(links.problems(build.default_root()), [])
        self.assertEqual(seen_it_skip.problems(build.default_root()), [])

    def test_real_reading_times_match(self):
        from checks import reading_time
        self.assertEqual(reading_time.problems(build.default_root()), [])

    def test_every_real_icon_is_readable(self):
        d = os.path.join(build.default_root(), "assets", "icons")
        names = [f[:-4] for f in os.listdir(d) if f.endswith(".svg")]
        self.assertGreater(len(names), 0)
        for n in names:
            vb, body = build.read_icon(build.default_root(), n)
            self.assertEqual(len(vb.split()), 4, n)
            self.assertTrue(body.strip(), n)


class Scenes(unittest.TestCase):
    """The drawn pages: scene files written by tools/make_scenes.py from tools/scenes/."""

    def test_component_frame_builds_with_its_icons(self):
        from components import draw
        f = draw.Frame("test", 1, ["deltas--add-wins"])
        s, h = draw.phone(20, f.y, "Ana", [("milk", "h"), ("eggs", "g")])
        f.add(s)
        f.y += h
        out = build.inline_icons(build.default_root(), f.svg(), "test")
        self.assertIn('<symbol id="icon-add-wins"', out)
        self.assertIn(">Ana's phone<", out)

    def test_two_long_badges_stay_inside_the_frame(self):
        import re
        from components import draw
        f = draw.Frame("test", 1, ["deltas--remove-wins", "deltas--last-writer-wins"])
        rects = [(float(x), float(w)) for x, w in re.findall(r'<rect x="([\d.]+)" y="18" width="([\d.]+)" height="40"', f.svg())]
        self.assertEqual(len(rects), 2)
        self.assertLessEqual(max(x + w for x, w in rects), f.w - 16)
        sizes = [int(s) for s in re.findall(r'font-size="(\d+)"', f.svg())]
        self.assertGreaterEqual(min(sizes), 18)

    def test_hidden_row_gets_the_tombstone_icon(self):
        from components import draw
        f = draw.Frame("test", 1, [])
        s, h = draw.phone(20, f.y, "Ben", [("bread", "n"), ("milk Ana#1", "t")])
        f.add(s)
        f.y += h
        out = build.inline_icons(build.default_root(), f.svg(), "test")
        self.assertIn('<symbol id="icon-tombstone"', out)
        self.assertIn('stroke-dasharray="5 4"', out)

    def test_real_scenes_match_make_scenes(self):
        import make_scenes
        root = build.default_root()
        for rel, text in make_scenes.all_scenes().items():
            with open(os.path.join(root, rel), encoding="utf-8") as f:
                self.assertEqual(f.read(), text, rel + ": run python3 tools/make_scenes.py, then tools/build.py")

    def test_path_pictures_read_alone(self):
        """The 15-minute path: no picture points to another page or frame, and a frame circle shows the step number."""
        import re
        from scenes import path15
        pics = path15.scenes()
        self.assertGreaterEqual(len(pics), 7)
        for rel, text in pics.items():
            words = " ".join(re.findall(r"<text[^>]*>([^<]*)</text>", text))
            self.assertIsNone(re.search(r"\b(page|chapter|frame) \d", words, re.I), rel + ": " + words)
            step = re.search(r"05-the-15-minute-path-(\d)-", rel).group(1)
            circle = re.search(r'<circle cx="38" cy="38" r="22" fill="[^"]+"/><text x="38" y="46"[^>]*>([^<]*)</text>', text)
            if circle:
                self.assertEqual(circle.group(1), step, rel)

    def test_renumber_changes_only_the_frame_circle(self):
        from components import draw
        f = draw.Frame("test", 4, [])
        f.add(draw.T("4", 100, 100))
        out = draw.renumber(f.svg(), 9)
        self.assertIn('text-anchor="middle">9</text>', out)
        self.assertIn('>4</text>', out)

    def test_real_scenes_stay_readable_on_a_page(self):
        import re
        import make_scenes
        for rel, text in make_scenes.all_scenes().items():
            w = int(re.search(r'<svg [^>]*width="(\d+)"', text).group(1))
            self.assertLessEqual(w, 900, rel)  # GitHub shows about 830 px; wider pictures shrink their text
            sizes = [float(x) for x in re.findall(r'font-size="([\d.]+)"', text)]
            self.assertGreaterEqual(min(sizes), 18, rel)


if __name__ == "__main__":
    unittest.main()
