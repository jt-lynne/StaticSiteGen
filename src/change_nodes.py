from textnode import TextNode , TextType
from htmlnode import LeafNode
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

def split_nodes_image(old_nodes):
    new_nodes = []
    for old_node in old_nodes:
        if old_node.text_type != TextType.PLAIN:
            new_nodes.append(old_node)
        elif old_node.text_type == TextType.PLAIN:
            img_tups = extract_markdown_images(old_node.text)
            if len(img_tups) == 0:
                new_nodes.append(old_node)
            else:
                remaining_text = old_node.text
                for img_tup in img_tups:
                    alt_text, url = img_tup
                    split_texts = remaining_text.split(f"![{alt_text}]({url})", 1)   
                    if split_texts[0] != "":
                        new_nodes.append(TextNode(split_texts[0], TextType.PLAIN))
                    new_nodes.append(TextNode(alt_text, TextType.IMAGE, url))
                    remaining_text = split_texts[1]
                if remaining_text != "":
                    new_nodes.append(TextNode(remaining_text, TextType.PLAIN))
    return new_nodes

def split_nodes_link(old_nodes):
    new_nodes = []
    for old_node in old_nodes:
        if old_node.text_type != TextType.PLAIN:
            new_nodes.append(old_node)
        elif old_node.text_type == TextType.PLAIN:
            link_tups = extract_markdown_links(old_node.text)
            if len(link_tups) == 0:
                new_nodes.append(old_node)
            else:
                remaining_text = old_node.text
                for link_tup in link_tups:
                    alt_text, url = link_tup
                    split_texts = remaining_text.split(f"[{alt_text}]({url})", 1)   
                    if split_texts[0] != "":
                        new_nodes.append(TextNode(split_texts[0], TextType.PLAIN))
                    new_nodes.append(TextNode(alt_text, TextType.LINK, url))
                    remaining_text = split_texts[1]
                if remaining_text != "":
                    new_nodes.append(TextNode(remaining_text, TextType.PLAIN))
    return new_nodes

def text_to_textnodes(text):
    result = [TextNode(text, TextType.PLAIN)]
    result = split_nodes_delimiter(result, "**", TextType.BOLD)
    result = split_nodes_delimiter(result, "_", TextType.ITALIC)
    result = split_nodes_delimiter(result, "`", TextType.CODE)
    result = split_nodes_image(result)
    result = split_nodes_link(result)
    return result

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

def extract_title(markdown):
    split_lines = markdown.split("\n")
    for line in split_lines:
        if line.startswith("# "):
            return line[2:].strip()
    raise Exception("No h1 markdown found")
