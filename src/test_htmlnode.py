import unittest

from htmlnode import HTMLNode, LeafNode, ParentNode

class TestHTMLNode(unittest.TestCase):
      def test_props_to_html_props(self):
            node = HTMLNode(props={"href": '"www.boot.dev"', "target": '"_stuff"'},)
            result = node.props_to_html()
            self.assertEqual(result, ' href="www.boot.dev" target="_stuff"')

      def test_props_to_html_no_props(self):
            node = HTMLNode()
            result = node.props_to_html()
            self.assertEqual(result, "")
        
      def test_html_repr(self):
            node=HTMLNode(value="This is a test node", props={"href": "www.boot.dev", "target": "_stuff"})
            self.assertEqual(repr(node), "HTMLNode(None, This is a test node, None, {'href': 'www.boot.dev', 'target': '_stuff'})")

      def test_leaf_repr(self):
            node = LeafNode("p", "Hello World")
            self.assertEqual(repr(node), "LeafNode(p, Hello World, None)")
      
      def leaf_to_html_no_prop(self):
            node = LeafNode("p", "This is a test node with no props")
            result = node.props_to_html()
            self.assertEqual(result, "<p>This is a test node with no props</p>")

      def leaf_to_html_props(self):
            node = LeafNode("a", "Click me!", {"href": "boot.dev"})
            result = node.to_html()
            self.assertEqual(result, '<a href="boot.dev>Click me!</a>')

      def test_to_html_with_children(self):
            child_node = LeafNode("span", "child")
            parent_node = ParentNode("div", [child_node])
            self.assertEqual(
                  parent_node.to_html(), 
                  "<div><span>child</span></div>"
            )

      def test_to_html_with_grandchildren(self):
            grandchild_node = LeafNode("b", "grandchild")
            child_node = ParentNode("span", [grandchild_node])
            parent_node = ParentNode("div", [child_node])
            self.assertEqual(
                  parent_node.to_html(),
                  "<div><span><b>grandchild</b></span></div>",
            )