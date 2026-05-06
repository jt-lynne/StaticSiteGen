import re

def markdown_to_blocks(markdown):
    result = [] 
    split_texts = markdown.split("\n\n")
    for split_text in split_texts:
        if split_text.strip() != "":
            result.append(split_text.strip())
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
