import unittest

from splitter import (
    split_nodes_delimiter,
    split_nodes_image,
    split_nodes_link,
    text_to_textnodes,
)
from textnode import TextNode, TextType


class TestSplitTextNode(unittest.TestCase):

    def test_eq(self):
        old_nodes = []
        old_nodes.append(TextNode("This is a text node", TextType.TEXT))
        delimiter = '`'
        text_type = TextType.CODE
        new_nodes = split_nodes_delimiter(old_nodes, delimiter, text_type )
        self.assertEqual(old_nodes, new_nodes)

    def test_code(self):
        old_nodes = []
        old_nodes.append(TextNode("This is a code node with `if this then that`", TextType.TEXT))
        delimiter = '`'
        text_type = TextType.CODE
        new_nodes = split_nodes_delimiter(old_nodes, delimiter, text_type )
        expected_nodes = [
            TextNode("This is a code node with ", TextType.TEXT),
            TextNode("if this then that", TextType.CODE)
        ]
        self.assertEqual(expected_nodes, new_nodes)

    def test_code2(self):
        old_nodes = []
        old_nodes.append(TextNode("This is a `code node` with `if this then that`", TextType.TEXT))
        delimiter = '`'
        text_type = TextType.CODE
        new_nodes = split_nodes_delimiter(old_nodes, delimiter, text_type )
        expected_nodes = [
            TextNode("This is a ", TextType.TEXT),
            TextNode("code node", TextType.CODE),
            TextNode(" with ", TextType.TEXT),
            TextNode("if this then that", TextType.CODE)
        ]
        self.assertEqual(expected_nodes, new_nodes)

    def test_bold(self):
        old_nodes = []
        old_nodes.append(TextNode("This **is** a `code node` with `if this then that`", TextType.TEXT))
        delimiter = '**'
        text_type = TextType.BOLD
        new_nodes = split_nodes_delimiter(old_nodes, delimiter, text_type )
        expected_nodes = [
            TextNode("This ", TextType.TEXT),
            TextNode("is", TextType.BOLD),
            TextNode(" a `code node` with `if this then that`", TextType.TEXT)
        ]
        self.assertEqual(expected_nodes, new_nodes)

    def test_split_images(self):
        node = TextNode(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and another ![second image](https://i.imgur.com/3elNhQu.png)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode("This is text with an ", TextType.TEXT),
                TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
                TextNode(" and another ", TextType.TEXT),
                TextNode("second image", TextType.IMAGE, "https://i.imgur.com/3elNhQu.png"),
            ],
            new_nodes,
        )

    def test_split_links(self):
        node = TextNode(
            "This is text with an [google](https://www.google.com) and another [yahoo place](https://www.yahoo.com/place)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_link([node])
        self.assertListEqual(
            [
                TextNode("This is text with an ", TextType.TEXT),
                TextNode("google", TextType.LINK, "https://www.google.com"),
                TextNode(" and another ", TextType.TEXT),
                TextNode("yahoo place", TextType.LINK, "https://www.yahoo.com/place"),
            ],
            new_nodes,
        )

    def test_split_markdown_text(self):
        markdown_text = "This is **text** with an _italic_ word and a `code block` and an ![obi wan image](https://i.imgur.com/fJRm4Vk.jpeg) and a [link](https://boot.dev)"
        expected_nodes = [
            TextNode("This is ", TextType.TEXT),
            TextNode("text", TextType.BOLD),
            TextNode(" with an ", TextType.TEXT),
            TextNode("italic", TextType.ITALIC),
            TextNode(" word and a ", TextType.TEXT),
            TextNode("code block", TextType.CODE),
            TextNode(" and an ", TextType.TEXT),
            TextNode("obi wan image", TextType.IMAGE, "https://i.imgur.com/fJRm4Vk.jpeg"),
            TextNode(" and a ", TextType.TEXT),
            TextNode("link", TextType.LINK, "https://boot.dev"),
        ]
        self.assertListEqual(expected_nodes, text_to_textnodes(markdown_text))

if __name__ == "__main__":
    unittest.main()
