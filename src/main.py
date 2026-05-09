from building_functs import copy_files_recursive, generate_page, generate_pages_recursive

def main():
    copy_files_recursive("static", "public")
    generate_pages_recursive("content", "template.html", "public")

main()