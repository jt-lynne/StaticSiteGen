from enum import Enum
from htmlnode import ParentNode
from textnode import TextNode, TextType
from change_nodes import text_node_to_html_node, text_to_textnodes

class BlockType(Enum):
    PARA = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UN_LIST = "unordered_list"
    O_LIST = "ordered_list"

def markdown_to_blocks(markdown):
    result = [] 
    split_texts = markdown.split("\n\n")
    for split_text in split_texts:
        if split_text.strip() != "":
            result.append(split_text.strip())
    return result

def block_to_block_type(block):
    if block.startswith("#"):
        level = 0
        for char in block:
            if char == "#":
                level += 1
            else:
                break
        if 1 <= level <= 6 and block[level] == " ":
            return BlockType.HEADING
    elif block.startswith("```"):
        if block.endswith("```"):
            return BlockType.CODE
    elif block.startswith(">"):
        lines = block.split("\n")
        if all(line.startswith(">") for line in lines):
            return BlockType.QUOTE
    elif block.startswith("- "):
        lines = block.split("\n")
        if all(line.startswith("- ") for line in lines):
            return BlockType.UN_LIST
    elif block.startswith("1. "):
        lines = block.split("\n")
        for count, line in enumerate(lines):
            if not line.startswith(f"{count + 1}. "):
                break
            else:
                return BlockType.O_LIST
    else:
        return BlockType.PARA

# Starting markdown to HTML functions
def markdown_to_html_node(markdown):
    blocks = markdown_to_blocks(markdown)
    block_nodes = []
    for block in blocks:
        block_type = block_to_block_type(block)
        match block_type:
            case BlockType.HEADING:
                level = 0
                for char in block:
                    if char == "#":
                        level += 1
                    else:
                        break
                if 1 <= level <= 6 and block[level] == " ":
                    tag = f"h{level}"
                    content = block[level + 1:]
                    kids = text_to_children(content)
                    block_nodes.append(ParentNode(tag, kids))

            case BlockType.QUOTE:
                cleaned = []
                split_lines = block.split("\n")
                for line in split_lines:
                    cleaned.append(line.lstrip("> ").strip())
                content = " ".join(cleaned)
                kids = text_to_children(content)
                block_nodes.append(ParentNode("blockquote", kids))
                
            case BlockType.PARA:
                cleaned_text = block.replace("\n", " ")
                kids = text_to_children(cleaned_text)
                block_nodes.append(ParentNode("p", kids))
            
            case BlockType.UN_LIST:
                split_lines = block.split("\n")
                parent_list = []
                for line in split_lines:
                    cleaned = line[2:]
                    kids = text_to_children(cleaned)
                    parent_list.append(ParentNode("li", kids))                  
                block_nodes.append(ParentNode("ul", parent_list))

            case BlockType.O_LIST:
                split_lines = block.split("\n")
                parent_list = []
                for line in enumerate(split_lines):
                    dot_index = line.find(".")
                    cleaned = line[dot_index + 2:]
                    kids = text_to_children(cleaned)
                    parent_list.append(ParentNode("li", kids))                  
                block_nodes.append(ParentNode("ol", parent_list))

            case BlockType.CODE:
                cleaned_text = block[4:-3]
                code_text = TextNode(cleaned_text, TextType.PLAIN)
                html_node = text_node_to_html_node(code_text)
                code_parent = ParentNode("code", [html_node])
                block_nodes.append(ParentNode("pre", [code_parent]))

            case _:
                raise ValueError(f"unknown block type: {block_type}")
    return ParentNode("div", block_nodes)

def text_to_children(string):
    text_nodes = text_to_textnodes(string)
    html_nodes = []
    for text_node in text_nodes:
        html_nodes.append(text_node_to_html_node(text_node))
    return html_nodes