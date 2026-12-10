import tempfile
import unittest
from pathlib import Path

from check_site import check_case_study, parse_front_matter

HEADINGS = ["The problem", "What I built", "How it works", "Results", "What I'd do next", "Proof"]


def make_page(words=320, label=True, dash=False, order=None, theme="data", diagram="x.svg"):
    filler = " ".join(["word"] * (words // len(HEADINGS)))
    sections = []
    for h in (order or HEADINGS):
        body = filler
        if h == "Results" and label:
            body += ' <span class="label measured">Measured</span>'
        if h == "How it works":
            body += f"\n\n![Flow](/assets/diagrams/{diagram})"
        sections.append(f"## {h}\n\n{body}\n")
    text = "\n".join(sections)
    if dash:
        text += "\nA claim — with a dash.\n"
    fm = f"---\nlayout: case-study\ntitle: T\nsummary: S\ntheme: {theme}\norder: 1\nadopted: true\n---\n"
    return fm + text


class CheckerTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        (self.root / "assets/diagrams").mkdir(parents=True)
        (self.root / "assets/diagrams/x.svg").write_text("<svg/>", encoding="utf-8")

    def tearDown(self):
        self.tmp.cleanup()

    def problems(self, text):
        return check_case_study(text, self.root)

    def test_front_matter_parses(self):
        fm, body = parse_front_matter("---\ntitle: A: b\norder: 2\n---\nhello\n")
        self.assertEqual(fm, {"title": "A: b", "order": "2"})
        self.assertEqual(body.strip(), "hello")

    def test_good_page_passes(self):
        self.assertEqual(self.problems(make_page()), [])

    def test_missing_label_fails(self):
        self.assertTrue(any("label" in p for p in self.problems(make_page(label=False))))

    def test_em_dash_fails(self):
        self.assertTrue(any("em dash" in p for p in self.problems(make_page(dash=True))))

    def test_too_long_fails(self):
        self.assertTrue(any("words" in p for p in self.problems(make_page(words=600))))

    def test_headings_out_of_order_fail(self):
        swapped = ["What I built", "The problem"] + HEADINGS[2:]
        self.assertTrue(any("headings" in p for p in self.problems(make_page(order=swapped))))

    def test_bad_theme_fails(self):
        self.assertTrue(any("theme" in p for p in self.problems(make_page(theme="misc"))))

    def test_missing_diagram_fails(self):
        self.assertTrue(any("diagram" in p for p in self.problems(make_page(diagram="nope.svg"))))


if __name__ == "__main__":
    unittest.main()
