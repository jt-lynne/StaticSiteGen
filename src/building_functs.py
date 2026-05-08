import os
import shutil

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
