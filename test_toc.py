import unittest

from toc import build_toc, extract_headings, slugify


class TestToc(unittest.TestCase):
    def test_slugify(self):
        self.assertEqual(slugify("Hello, World!"), "hello-world")

    def test_extract_skips_fenced_code(self):
        md = "# A\n```md\n# not a heading\n```\n## B"
        self.assertEqual(list(extract_headings(md)), [(1, "A"), (2, "B")])

    def test_build_toc_indentation(self):
        md = "# Top\n## Sub\n### Deep"
        self.assertEqual(
            build_toc(md),
            "- [Top](#top)\n  - [Sub](#sub)\n    - [Deep](#deep)",
        )


if __name__ == "__main__":
    unittest.main()
