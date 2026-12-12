import unittest

from block import BlockType, block_to_block_type, markdown_to_html_node


class TestBlock_to_BlockType(unittest.TestCase):

    def test_block_to_block_type(self):
        block_type = block_to_block_type("para")
        self.assertEqual(BlockType.PARAGRAPH, block_type)

        block_type = block_to_block_type(">i am quoting")
        self.assertEqual(BlockType.QUOTE, block_type)

        block_type = block_to_block_type("# heading 1")
        self.assertEqual(BlockType.HEADING, block_type)

        block_type = block_to_block_type("## heading 2")
        self.assertEqual(BlockType.HEADING, block_type)

        block_type = block_to_block_type("### heading 3")
        self.assertEqual(BlockType.HEADING, block_type)

        block_type = block_to_block_type("#### heading 4")
        self.assertEqual(BlockType.HEADING, block_type)

        block_type = block_to_block_type("##### heading 5")
        self.assertEqual(BlockType.HEADING, block_type)

        block_type = block_to_block_type("###### heading 6")
        self.assertEqual(BlockType.HEADING, block_type)

        block_type = block_to_block_type("- *\n- **")
        self.assertEqual(BlockType.ULIST, block_type)

        block_type = block_to_block_type("1. first\n2. second")
        self.assertEqual(BlockType.OLIST, block_type)

        block_type = block_to_block_type("1. first\n2. second\n")
        self.assertEqual(BlockType.OLIST, block_type)

        block_type = block_to_block_type("1. first\n3. second")
        self.assertEqual(BlockType.PARAGRAPH, block_type)

        block_type = block_to_block_type("- *\n**")
        self.assertEqual(BlockType.PARAGRAPH, block_type)

    def test_paragraphs(self):
        md = """
This is **bolded** paragraph
text in a p
tag here

This is another paragraph with _italic_ text and `code` here

"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><p>This is <b>bolded</b> paragraph text in a p tag here</p><p>This is another paragraph with <i>italic</i> text and <code>code</code> here</p></div>",
        )


    def test_codeblock(self):
        md = """
```
This is text that _should_ remain
the **same** even with inline stuff
```
"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><pre><code>This is text that _should_ remain\nthe **same** even with inline stuff\n</code></pre></div>",
        )

def test_headings(self):
    md = """
# Titel mit **bold**

###### Ebene sechs
"""
    html = markdown_to_html_node(md).to_html()
    self.assertEqual(
        html,
        "<div><h1>Titel mit <b>bold</b></h1><h6>Ebene sechs</h6></div>",
    )

def test_quote(self):
    md = """
> Das ist ein
>Zitat mit _italic_
"""
    html = markdown_to_html_node(md).to_html()
    self.assertEqual(
        html,
        "<div><blockquote>Das ist ein Zitat mit <i>italic</i></blockquote></div>",
    )

def test_unordered_list(self):
    md = """
- erster Punkt
- zweiter mit `code`
- Bindestrich am Ende -
"""
    html = markdown_to_html_node(md).to_html()
    self.assertEqual(
        html,
        "<div><ul><li>erster Punkt</li><li>zweiter mit <code>code</code></li><li>Bindestrich am Ende -</li></ul></div>",
    )

def test_ordered_list(self):
    md = """
1. eins
2. zwei mit [link](https://boot.dev)
"""
    html = markdown_to_html_node(md).to_html()
    self.assertEqual(
        html,
        '<div><ol><li>eins</li><li>zwei mit <a href="https://boot.dev">link</a></li></ol></div>',
    )

if __name__ == "__main__":
    unittest.main()
