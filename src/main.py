from textnode import TextNode , TextType
from building_functs import copy_files_recursive

def main():
    copy_files_recursive("static", "public")

main()