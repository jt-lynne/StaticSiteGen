import unittest

from textnode import TextNode, TextType


class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node, node2)

    def test_not_eq_type(self):
        node = TextNode("This is second test node", TextType.BOLD)
        node2 = TextNode("This is second test node", TextType.ITALIC)
        self.assertNotEqual(node, node2)
    
    def test_not_eq_text(self):
        node = TextNode("This is third test node", TextType.PLAIN)
        node2 = TextNode("This is third test", TextType.PLAIN)
        self.assertNotEqual(node, node2)

    def test_not_eq_url(self):
        node = TextNode("This is fourth test node", TextType.LINK, "www.boot.dev")
        node2 = TextNode("This is fourth test node", TextType.LINK)
        self.assertNotEqual(node, node2)

        
if __name__ == "__main__":
    unittest.main()