import unittest

from textnode import TextNode, TextType, text_node_to_html_node


class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node1 = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node1, node2)

        node3 = TextNode("This is a text node", TextType.ITALIC)
        node4 = TextNode("This is a text node", TextType.ITALIC)
        self.assertEqual(node3, node4)

        node5 = TextNode("This is a text node", TextType.PLAIN)
        node6 = TextNode("This is a text node", TextType.PLAIN)
        self.assertEqual(node5, node6)

        node7 = TextNode("This is a text node", TextType.LINK)
        node8 = TextNode("This is a text node", TextType.LINK)
        self.assertEqual(node7, node8)

        node9  = TextNode("This is a text node", TextType.IMAGE)
        node10 = TextNode("This is a text node", TextType.IMAGE)
        self.assertEqual(node9, node10)

    def test_neq1(self):
        node1 = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.ITALIC)
        self.assertNotEqual(node1, node2)

        node3 = TextNode("This is a text node", TextType.ITALIC)
        node4 = TextNode("This is a text node", TextType.PLAIN)
        self.assertNotEqual(node3, node4)

        node5 = TextNode("This is a text node", TextType.PLAIN)
        node6 = TextNode("This is a text node", TextType.LINK)
        self.assertNotEqual(node5, node6)

        node7 = TextNode("This is a text node", TextType.LINK)
        node8 = TextNode("This is a text node", TextType.IMAGE)
        self.assertNotEqual(node7, node8)

    def test_neq2(self):
        node9  = TextNode("This is a text node", TextType.LINK)
        node10 = TextNode("This is a text node", TextType.LINK, "https://www.google.de")
        self.assertNotEqual(node9, node10)

        node10  = TextNode("This is a text node",  TextType.LINK, "https://www.google.de")
        node11  = TextNode("This is another node", TextType.LINK, "https://www.google.de")
        self.assertNotEqual(node10, node11)

    def test_3(self):
        node9  = TextNode("This is a text node", TextType.LINK, None)
        node10 = TextNode("This is a text node", TextType.LINK, "https://www.google.de")
        self.assertNotEqual(node9, node10)

        node10  = TextNode("This is a text node",  TextType.LINK)
        node11  = TextNode("This is another node", TextType.LINK)
        self.assertNotEqual(node10, node11)

    def test_text(self):
        node = TextNode("This is a text node", TextType.TEXT)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, None)
        self.assertEqual(html_node.value, "This is a text node")

if __name__ == "__main__":
    unittest.main()
