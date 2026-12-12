import unittest

from main import extract_title


class TestMain(unittest.TestCase):
    def test_extract_title(self):
        md = """
# My bold blog
"""

        title = extract_title(md)
        self.assertEqual(
            title, "My bold blog"
        )

    def test_no_extract_title(self):
        md = """
## My bold blog
"""
        try:
            extract_title(md)
            self.assertRaises(ValueError)
        except(ValueError):
            print()

if __name__ == "__main__":
    unittest.main()
