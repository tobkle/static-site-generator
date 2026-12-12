

from typing import Any


class HTMLNode:
    def __init__(
        self,
        tag:       None | str = None,
        value:     None | str = None,
        children:  None | list[Any] = None,
        props:     None | dict[str, str | int] = None ) -> None:

        self.tag: None | str = tag
        self.value:  None | str = value
        self.children:  None | list[HTMLNode] = children
        self.props:  None | dict[str, str | int] = props

    def to_html(self) -> str:
        raise NotImplementedError("")

    def props_to_html(self) -> str:
        props_string: str = ""
        if self.props is None:
            return props_string
        for prop_key in self.props:
            if prop_key is not None and prop_key != "" and self.props[prop_key] is not None and self.props[prop_key] != "":
                props_string += f' {prop_key}="{self.props[prop_key]}"'
        return props_string

    def __eq__(self, other):
        if not isinstance(other, HTMLNode):
            return NotImplemented
        return (
            self.tag          == other.tag
            and self.value    == other.value
            and self.children == other.children
            and self.props    == other.props
        )

    def __repr__(self) -> str:
        text = f'HTMLNode(tag: {self.tag}, value: {self.value}, children: {self.children}, props: {self.props})'
        return text

class LeafNode(HTMLNode):
    def __init__(
        self,
        tag:       None | str = None,
        value:     None | str = "",
        props:     None | dict[str, str | int] = None ) -> None:

        super().__init__(tag, value, None, props)

    def to_html(self) -> str:
        html = ""
        prop_string = ""
        # img nodes legitimately have an empty value
        if self.value is None or (self.value == "" and self.tag != "img"):
            raise ValueError("All LeafNodes need to have a value")
        if self.props:
            for prop in self.props:
                if prop is not None and self.props[prop] is not None:
                    prop_string += f' {prop}="{self.props[prop]}"'
        if self.tag is None:
            html = f"{self.value}"
        else:
            html = f"<{self.tag}{prop_string}>{self.value}</{self.tag}>"
        return html

    def __repr__(self) -> str:
        text = f'LeafNode(tag: {self.tag}, value: {self.value}, props: {self.props})'
        return text

class ParentNode(HTMLNode):
    def __init__(
        self,
        tag:       None | str = None,
        children:  list[Any] = [],
        props:     None | dict[str, str | int] = None ) -> None:

        super().__init__(tag, None, children, props)

    def to_html(self) -> str:
        html = ""
        prop_string = ""
        children_string = ""

        if self.tag is None:
            raise ValueError("ParentNode requires a <tag>")
        if self.children is None:
            raise ValueError("ParentNode requires children")
        if self.props:
            for prop in self.props:
                if prop is not None and self.props[prop] is not None:
                    prop_string += f' {prop}="{self.props[prop]}"'
        if len(self.children) > 0:
            for child in self.children:
                children_string += child.to_html()
        html = f"<{self.tag}>{prop_string}{children_string}</{self.tag}>"
        return html

    def __repr__(self) -> str:
        text = f'ParentNode(tag: {self.tag}, props: {self.props})'
        return text
