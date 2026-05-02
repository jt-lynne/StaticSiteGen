import unittest

from htmlnode import HTMLNode

class TestHTMLNode(unittest.TestCase):
        def test_props_to_html_props(self):
            node = HTMLNode(props={"href": '"www.boot.dev"', "target": '"_stuff"'},)
            result = node.props_to_html()
            self.assertEqual(result, ' href="www.boot.dev" target="_stuff"')

        def test_props_to_html_no_props(self):
              node = HTMLNode()
              result = node.props_to_html()
              self.assertEqual(result, "")
        
        def test_repr(self):
              node=HTMLNode(value="This is a test node", props={"href": "www.boot.dev", "target": "_stuff"})
              self.assertEqual(first=repr(node), second="HTMLNode(None, This is a test node, None, {'href': 'www.boot.dev', 'target': '_stuff'})")
