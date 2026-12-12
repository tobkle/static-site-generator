from enum import Enum

from htmlnode import LeafNode


class TextType(Enum):
    TEXT     = "text"
    PLAIN    = "plain"
    BOLD     = "bold"
    ITALIC   = "italic"
    LINK     = "link"
    IMAGE    = "image"
    CODE     = "code"

class TextNode:

    def __init__(self, text: str, text_type: TextType, url: str | None = None) -> None:
        self.text      : str         = text
        self.text_type : TextType    = text_type
        self.url       : str | None  = url

    def __eq__(self, other) -> bool:
        return bool(self.text == other.text and self.text_type == other.text_type and self.url == other.url)

    def __repr__(self) -> str:
        text = f"TextNode({self.text}, {self.text_type.value}, {self.url})"
        return text

def text_node_to_html_node(text_node: TextNode) -> LeafNode:
    if isinstance(text_node, TextNode):
        if text_node.text_type == TextType.TEXT:
            return LeafNode(None, text_node.text)
        if text_node.text_type == TextType.BOLD:
            return LeafNode("b", text_node.text)
        if text_node.text_type == TextType.ITALIC:
            return LeafNode("i", text_node.text)
        if text_node.text_type == TextType.CODE:
            return LeafNode("code", text_node.text)
        if text_node.text_type == TextType.LINK:
            if text_node.url is not None:
                return LeafNode("a", text_node.text, { "href": text_node.url, "target": "_blank"})
            return LeafNode("a", text_node.text)
        if text_node.text_type == TextType.IMAGE:
            if text_node.url is not None and text_node.text is not None:
                return LeafNode("img", "", { "src": text_node.url, "alt": text_node.text })
            return LeafNode("img", "", { "src": "#", "alt": "" } )
    raise TypeError("No TextNode provided")
