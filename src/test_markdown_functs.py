import unittest

from markdown_functs import markdown_to_blocks, BlockType, block_to_block_type, markdown_to_html_node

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

class TestMarkdownToHTML(unittest.TestCase):
    def test_paragraphs(self):
        md = """
This is **bolded** paragraph
text in a p
tag here

This is another paragraph with _italic_ text and `code` here

"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><p>This is <b>bolded</b> paragraph text in a p tag here</p><p>This is another paragraph with <i>italic</i> text and <code>code</code> here</p></div>",
        )

    def test_codeblock(self):
        md = """
```
This is text that _should_ remain
the **same** even with inline stuff
```
"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><pre><code>This is text that _should_ remain\nthe **same** even with inline stuff\n</code></pre></div>",
        )

