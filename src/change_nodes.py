from textnode import TextNode , TextType
from htmlnode import HTMLNode, LeafNode, ParentNode
import re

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

def split_nodes_delimiter(old_nodes, delimiter, text_type):
    new_nodes = []
    for old_node in old_nodes:
        if old_node.text_type != TextType.PLAIN:
            new_nodes.append(old_node)
        elif old_node.text_type == TextType.PLAIN:
            split_texts = old_node.text.split(delimiter)
            if len(split_texts) % 2 == 0:
                raise Exception(f"Missing a {delimiter}, not vaild markdown")
            chunk_nodes = []
            for i, split_text in enumerate(split_texts):
                if i % 2 == 0:
                    chunk_nodes.append(TextNode(split_text, TextType.PLAIN))
                else:
                    chunk_nodes.append(TextNode(split_text, text_type))
            new_nodes.extend(chunk_nodes)
    return new_nodes

def extract_markdown_images(text):
    result = []
    matches = re.findall(r"!\[([^\[\]]*)\]\(([^\(\)]*)\)", text)
    for match in matches:
        alt_text = match[0]
        url = match[1]
        tups = (alt_text, url)
        result.append(tups)
    return result

def extract_markdown_links(text):
    result = []
    matches = re.findall(r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)", text)
    for match in matches:
        alt_text = match[0]
        url = match[1]
        tups = (alt_text, url)
        result.append(tups)
    return result