import unittest

from htmlnode import HTMLNode


class TestHTMLNode(unittest.TestCase):
    def test_neq(self):
        node1 = HTMLNode()
        node2 = HTMLNode("h1")
        self.assertNotEqual(node1, node2)

        node3 = HTMLNode("h1")
        node4 = HTMLNode("h1", "This is a HTML Node")
        self.assertNotEqual(node3, node4)

        node5 = HTMLNode("h1", "This is a HTML Node")
        node6 = HTMLNode("h1", "This is a HTML Node", [])
        self.assertNotEqual(node5, node6)

        node7 = HTMLNode("h1", "This is a HTML Node", [])
        node8 = HTMLNode("h1", "This is a HTML Node", [], {})
        self.assertNotEqual(node7, node8)

        node9  = HTMLNode("a", "https://www.google.de", [])
        node10 = HTMLNode("a", "https://www.google.de", [], { "href": "https://www.google.de", "target": "_blank"})
        self.assertNotEqual(node9, node10)

        node11  = HTMLNode("a", "https://www.google.de", [], { "href": "https://www.google.de", "target": "_blank"})
        node12  = HTMLNode("a", "https://www.google.de", [node10], { "href": "https://www.google.de", "target": "_blank"})
        self.assertNotEqual(node11, node12)

    def test_eq(self):
        node1 = HTMLNode("a", "https://www.google.de", [], { "href": "https://www.google.de", "target": "_blank"})
        node2 = HTMLNode("a", "https://www.google.de", [], { "href": "https://www.google.de", "target": "_blank"})
        self.assertEqual(node1, node2)

    def test_deep_eq(self):
        node1 = HTMLNode("a", "https://www.google.de", [], { "href": "https://www.google.de", "target": "_blank"})
        node2 = HTMLNode("a", "https://www.google.de", [], { "href": "https://www.google.de", "target": "_blank"})

        node11  = HTMLNode("a", "https://www.google.de", [node1, node2], { "href": "https://www.google.de", "target": "_blank"})
        node12  = HTMLNode("a", "https://www.google.de", [node1, node2], { "href": "https://www.google.de", "target": "_blank"})
        self.assertEqual(node11, node12)

if __name__ == "__main__":
    unittest.main()
