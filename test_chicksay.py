import io
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

from chicksay import MOODS, bubble, chicksay, main, width


class ChicksayTest(unittest.TestCase):
    def test_one_line_bubble(self):
        self.assertEqual(bubble("hi"), " ____\n< hi >\n ----")

    def test_long_text_wraps_and_edges_line_up(self):
        rows = bubble("cheep " * 30, wrap=20).split("\n")[1:-1]
        self.assertGreater(len(rows), 1)
        self.assertEqual(len({width(row) for row in rows}), 1)

    def test_wide_characters_line_up(self):
        rows = bubble("你好\nhello").split("\n")[1:-1]
        self.assertEqual(len({width(row) for row in rows}), 1)

    def test_every_mood_changes_the_eye(self):
        for mood, eye in MOODS.items():
            self.assertIn(f">({eye})", chicksay("hi", mood))

    def test_empty_message(self):
        self.assertIn("<", bubble(""))

    def test_reads_piped_text(self):
        out = io.StringIO()
        with patch("sys.stdin", io.StringIO("from a pipe\n")), redirect_stdout(out):
            main([])
        self.assertIn("< from a pipe >", out.getvalue())


if __name__ == "__main__":
    unittest.main()
