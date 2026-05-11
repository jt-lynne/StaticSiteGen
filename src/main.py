import sys
from building_functs import copy_files_recursive, generate_pages_recursive

if len(sys.argv) > 1:
    basepath = sys.argv[1]
else:
    basepath = "/"



def main():
    copy_files_recursive("static", "docs")
    generate_pages_recursive("content", "template.html", "docs", basepath)

main()