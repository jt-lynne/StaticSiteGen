import os
import shutil
from pathlib import Path
from markdown_functs import markdown_to_html_node
from change_nodes import extract_title

def copy_files_recursive(source_path, dest_path, is_root=True):
    if is_root and os.path.exists(dest_path):
        shutil.rmtree(dest_path)
    if not os.path.exists(dest_path):
        os.mkdir(dest_path)

    source_items = os.listdir(source_path)
    for item in source_items:
        full_source_path = os.path.join(source_path, item)
        full_dest_path = os.path.join(dest_path, item)
        if os.path.isfile(full_source_path):
            shutil.copy(full_source_path, full_dest_path)
            print(f"{full_source_path} was copied to {full_dest_path}")
        else:
            copy_files_recursive(full_source_path, full_dest_path, is_root=False)

def generate_page(from_path, template_path, dest_path, basepath):
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")

    with open(from_path) as f:
        md_text = f.read()
    with open(template_path) as f:
        template_text = f.read()

    html_string = markdown_to_html_node(md_text).to_html()
    title = extract_title(md_text)
    updated_template = template_text.replace("{{ Title }}", title).replace("{{ Content }}", html_string)
    updated_html_links = updated_template.replace('href="/', f'href="{basepath}').replace('src="/', f'src="{basepath}')

    os.makedirs(os.path.dirname(dest_path), exist_ok=True)
    with open(dest_path , "w") as f:
        f.write(updated_html_links)

def generate_pages_recursive(dir_path_content, template_path, dest_dir_path, basepath):
    for file_name in os.listdir(dir_path_content):
        from_path = dir_path_content + "/" + file_name
        dest_path = dest_dir_path + "/" + file_name 
        if os.path.isfile(from_path):
            new_path = Path(dest_path).with_suffix(".html")
            generate_page(from_path, template_path, new_path, basepath)
        else:
            generate_pages_recursive(from_path, template_path, dest_path, basepath)