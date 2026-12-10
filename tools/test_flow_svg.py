import unittest
import xml.etree.ElementTree as ET

from flow_svg import render, wrap

NS = "{http://www.w3.org/2000/svg}"


class WrapTest(unittest.TestCase):
    def test_short_text_is_one_line(self):
        self.assertEqual(wrap("Click a button", 18), ["Click a button"])

    def test_long_text_wraps_on_words(self):
        self.assertEqual(
            wrap("Pull usage and billing from warehouse", 18),
            ["Pull usage and", "billing from", "warehouse"],
        )


class RenderTest(unittest.TestCase):
    def setUp(self):
        self.svg = render(["One", "Two & three", "Four"], title="Test flow")
        self.root = ET.fromstring(self.svg)

    def test_is_valid_svg_with_title(self):
        self.assertEqual(self.root.tag, NS + "svg")
        self.assertEqual(self.root.find(NS + "title").text, "Test flow")

    def test_one_box_per_step(self):
        self.assertEqual(len(self.root.findall(f".//{NS}rect[@class='step']")), 3)

    def test_one_arrow_between_each_pair(self):
        self.assertEqual(len(self.root.findall(f".//{NS}line[@class='arrow']")), 2)

    def test_text_is_escaped(self):
        texts = [t.text for t in self.root.iter(NS + "tspan")]
        self.assertIn("Two & three", texts)

    def test_rejects_empty(self):
        with self.assertRaises(ValueError):
            render([], title="x")


if __name__ == "__main__":
    unittest.main()
