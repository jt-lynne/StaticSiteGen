import re
from enum import Enum

class BlockType(Enum):
    PARA = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UN_LIST = "unordered_list"
    O_LIST = "ordered_list"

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
