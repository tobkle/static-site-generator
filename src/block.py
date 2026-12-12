from enum import Enum

from htmlnode import HTMLNode, ParentNode
from paragraph import markdown_to_blocks
from splitter import text_to_textnodes
from textnode import TextNode, TextType, text_node_to_html_node


class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    ULIST = "unordered_list"
    OLIST = "ordered_list"

def block_to_block_type(block: str) -> BlockType:
    block = block.strip("\n")
    lines = block.split("\n")

    if block.startswith(("# ", "## ", "### ", "#### ", "##### ", "###### ")):
        return BlockType.HEADING

    if len(lines) > 1 and lines[0].startswith("```") and lines[-1].startswith("```"):
        return BlockType.CODE

    if all(line.startswith(">") for line in lines):
        return BlockType.QUOTE

    if all(line.startswith("- ") for line in lines):
        return BlockType.ULIST

    if all(line.startswith(f"{i}. ") for i, line in enumerate(lines, start=1)):
        return BlockType.OLIST

    return BlockType.PARAGRAPH

def text_to_children(text: str) -> list[HTMLNode]:
    return [text_node_to_html_node(node) for node in text_to_textnodes(text)]

def paragraph_to_html_node(block: str) -> HTMLNode:
    text = " ".join(block.split("\n"))
    return ParentNode("p", text_to_children(text))

def heading_to_html_node(block: str) -> HTMLNode:
    level = len(block) - len(block.lstrip("#"))
    if not 1 <= level <= 6 or block[level:level + 1] != " ":
        raise ValueError(f"Invalid heading: {block!r}")
    return ParentNode(f"h{level}", text_to_children(block[level + 1:]))

def code_to_html_node(block: str) -> HTMLNode:
    if not (block.startswith("```\n") and block.endswith("```")):
        raise ValueError(f"Invalid code block: {block!r}")
    text = block[4:-3]
    code = text_node_to_html_node(TextNode(text, TextType.CODE))
    return ParentNode("pre", [code])

def quote_to_html_node(block: str) -> HTMLNode:
    lines = []
    for line in block.split("\n"):
        if not line.startswith(">"):
            raise ValueError(f"Invalid quote line: {line!r}")
        lines.append(line.removeprefix(">").strip())
    return ParentNode("blockquote", text_to_children(" ".join(lines)))

def ulist_to_html_node(block: str) -> HTMLNode:
    items = [
        ParentNode("li", text_to_children(line.removeprefix("- ")))
        for line in block.split("\n")
    ]
    return ParentNode("ul", items)

def olist_to_html_node(block: str) -> HTMLNode:
    items = [
        ParentNode("li", text_to_children(line.split(". ", 1)[1]))
        for line in block.split("\n")
    ]
    return ParentNode("ol", items)

BLOCK_CONVERTERS = {
    BlockType.PARAGRAPH: paragraph_to_html_node,
    BlockType.HEADING: heading_to_html_node,
    BlockType.CODE: code_to_html_node,
    BlockType.QUOTE: quote_to_html_node,
    BlockType.ULIST: ulist_to_html_node,
    BlockType.OLIST: olist_to_html_node,
}

def block_to_html_node(block: str) -> HTMLNode:
    return BLOCK_CONVERTERS[block_to_block_type(block)](block)

def markdown_to_html_node(markdown: str) -> HTMLNode:
    children = [block_to_html_node(block) for block in markdown_to_blocks(markdown)]
    return ParentNode("div", children)
