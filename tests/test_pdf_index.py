import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from tools.pdf_index import bounded, load_pages, rows, select


class IndexTests(unittest.TestCase):
    def test_order_and_bounds(self):
        self.assertEqual(list(select("3,1-3", 3)), [3, 1, 2])
        for arg in ("0", "2-1", "4", "1-99999999", "1,"):
            with self.assertRaises(ValueError):
                select(arg, 3)
        self.assertEqual(len(bounded(["a"*400], 80)), 80)

    def test_snippet(self):
        pages = ["", "ignore\nbefore\nTwo   WORDS\nafter\nignore"]
        self.assertIn("inspect image", next(rows(pages)))
        self.assertEqual(list(rows(pages, "2", "two words")),
                         ["p2 before | Two WORDS | after"])
        self.assertEqual(list(rows(pages, "1", "two words")), [])

    @patch("tools.pdf_index.subprocess.run")
    def test_cache_and_physical_page_numbers(self, run):
        run.return_value.stdout = b"A\f\fC\f"
        with tempfile.TemporaryDirectory() as tmp:
            cache = Path(tmp)
            pdf = cache / "test.pdf"
            pdf.write_bytes(b"first")
            a, pages = load_pages(pdf, cache)
            self.assertEqual(pages, ["A", "", "C"])
            self.assertEqual(load_pages(pdf, cache), (a, pages))
            self.assertEqual(run.call_count, 1)
            pdf.write_bytes(b"updated")
            self.assertNotEqual(a, load_pages(pdf, cache)[0])
            self.assertEqual(run.call_count, 2)
