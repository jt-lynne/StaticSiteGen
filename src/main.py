from textnode import TextNode , TextType
from htmlnode import HTMLNode, LeafNode, ParentNode

def main():
    test = TextNode("testing text", TextType.LINKS, "https://www.boot.dev")
    print(test)

def text_node_to_html_node(text_node):
    if text_node.text_type.value == None:
        raise Exception("TextNode needs TextType")
    elif text_node.text_type.value == "plain":
        return LeafNode(None, text_node.text, None)
    elif text_node.text_type.value == "bold":
        return LeafNode("b", text_node.text, None)
    elif text_node.text_type.value == "italic":
        return LeafNode("i", text_node.text, None)
    elif text_node.text_type.value == "code":
        return LeafNode("code", text_node.text)
    elif text_node.text_type.value == "link":
        return LeafNode("a", text_node.text, {"href": text_node.url})
    elif text_node.text_type.value == "image":
        return LeafNode("img", "", {"src": text_node.url, "alt": text_node.text})
