import unittest

from textnode import TextNode, TextType
from change_nodes import split_nodes_image, split_nodes_link
from markdown_functs import markdown_to_blocks, BlockType, block_to_block_type

class TestSplitNodesLinkAndImgs(unittest.TestCase):
    def test_split_images(self):
        node = TextNode(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and another ![second image](https://i.imgur.com/3elNhQu.png)",
            TextType.PLAIN,
        )
        new_nodes = split_nodes_image([node])
        self.assertListEqual(new_nodes,
            [
                TextNode("This is text with an ", TextType.PLAIN),
                TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
                TextNode(" and another ", TextType.PLAIN),
                TextNode(
                    "second image", TextType.IMAGE, "https://i.imgur.com/3elNhQu.png"
                ),
            ],
        )

    def test_split_links(self):
        node = TextNode(
             "This is text with a link [to boot dev](https://www.boot.dev) and [to youtube](https://www.youtube.com/@bootdotdev)",
             TextType.PLAIN,
        )
        new_nodes = split_nodes_link([node])
        self.assertListEqual(new_nodes, [
            TextNode("This is text with a link ", TextType.PLAIN),
            TextNode("to boot dev", TextType.LINK, "https://www.boot.dev"),
            TextNode(" and ", TextType.PLAIN),
            TextNode("to youtube", TextType.LINK, "https://www.youtube.com/@bootdotdev")
        ],)

class TestMarkdownToBlocks(unittest.TestCase):
    def test_markdown_to_blocks(self):
        md = """
This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "This is **bolded** paragraph",
                "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                "- This is a list\n- with items",
            ],
        )

    def test_markdown_to_blocks_headings(self):
        md = """
# This is a heading

This is **bolded** paragraph. Also, with some more text. 

This is another paragraph with _italic_ text and `code` here.
This is the same paragraph on a new line.
And perhaps another paragraph on a new line.

- This is a list
- with items
- and more items
"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "# This is a heading",
                "This is **bolded** paragraph. Also, with some more text.",
                "This is another paragraph with _italic_ text and `code` here.\nThis is the same paragraph on a new line.\nAnd perhaps another paragraph on a new line.",
                "- This is a list\n- with items\n- and more items",
            ],
        )
 
class TestBlockToBlockType(unittest.TestCase):
    def test_heading(self):
        md = """
# This is a heading
"""
        blocks = markdown_to_blocks(md)
        type = block_to_block_type(blocks[0])
        self.assertEqual(type, BlockType.HEADING)

    def test_o_lists(self):
        md = """
1. This is ordered list
2. This is another item
"""
        blocks = markdown_to_blocks(md)
        type = block_to_block_type(blocks[0])
        self.assertEqual(type, BlockType.O_LIST)
    
    def test_un_list(self):
        md = """
- this is unordered list
- this is another item
- maybe one more
"""
        blocks = markdown_to_blocks(md)
        type = block_to_block_type(blocks[0])
        self.assertEqual(type, BlockType.UN_LIST)
    
    def test_code(self):
        md = """
```
this is some code
and more code```
"""
        blocks = markdown_to_blocks(md)
        type = block_to_block_type(blocks[0])
        self.assertEqual(type, BlockType.CODE)
    
    def test_quote(self):
        md = """
>This is a quote
> This is also a quote
"""
        blocks = markdown_to_blocks(md)
        type = block_to_block_type(blocks[0])
        self.assertEqual(type, BlockType.QUOTE)
    
    def test_para(self):
        md = """
This is just a paragraph
"""
        blocks = markdown_to_blocks(md)
        type = block_to_block_type(blocks[0])
        self.assertEqual(type, BlockType.PARA)

