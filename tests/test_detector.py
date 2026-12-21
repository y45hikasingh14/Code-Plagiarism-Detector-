import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from detector import clean_tokens, make_chunks, similarity


def read_sample(name):
    path = os.path.join(os.path.dirname(__file__), "..", "samples", name)
    with open(path, encoding="utf-8") as f:
        return f.read()


class DetectorTests(unittest.TestCase):
    def test_names_and_numbers_become_markers(self):
        tokens = [t for t, _ in clean_tokens("total = a + 5")]
        self.assertEqual(tokens, ["ID", "=", "ID", "+", "NUM"])

    def test_comments_and_spacing_are_ignored(self):
        a = [t for t, _ in clean_tokens("x = 1  # note")]
        b = [t for t, _ in clean_tokens("y   =   2")]
        self.assertEqual(a, b)

    def test_chunks(self):
        tokens = [("a", 1), ("b", 1), ("c", 1), ("d", 1)]
        self.assertEqual(make_chunks(tokens, 2), {("a", "b"), ("b", "c"), ("c", "d")})

    def test_identical_code_is_100(self):
        code = "for i in range(3):\n    print(i)\n"
        self.assertEqual(similarity(code, code), 100.0)

    def test_renamed_variables_still_100(self):
        a = "def f(a, b):\n    return a + b\n"
        b = "def add(x, y):\n    return x + y\n"
        self.assertEqual(similarity(a, b), 100.0)

    def test_different_programs_score_low(self):
        a = "def f(a, b):\n    return a + b\n"
        b = "while True:\n    print('hi')\n    break\n"
        self.assertLess(similarity(a, b), 30)

    def test_sample_files(self):
        original = read_sample("original.py")
        self.assertEqual(similarity(original, read_sample("renamed_copy.py")), 100.0)
        self.assertLess(similarity(original, read_sample("different.py")), 30)


if __name__ == "__main__":
    unittest.main()