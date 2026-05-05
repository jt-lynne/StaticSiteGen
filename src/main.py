from textnode import TextNode , TextType
from htmlnode import HTMLNode, LeafNode, ParentNode

def main():
    test = TextNode("testing text", TextType.LINKS, "https://www.boot.dev")
    print(test)