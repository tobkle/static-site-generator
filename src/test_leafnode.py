
import unittest

from htmlnode import LeafNode


class TestLeafNode(unittest.TestCase):
    def test_neq(self):
        node1 = LeafNode()
        node2 = LeafNode("h1")
        self.assertNotEqual(node1, node2)

    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

    def test_leaf_to_html_h1(self):
        node = LeafNode("h1", "Hello, world!")
        self.assertEqual(node.to_html(), "<h1>Hello, world!</h1>")

if __name__ == "__main__":
    unittest.main()
