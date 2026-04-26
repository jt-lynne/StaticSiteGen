from textnode import TextNode
from textnode import TextType

def main():
    test = TextNode("testing text", TextType.LINKS, "https://www.boot.dev")
    print(test)

main()