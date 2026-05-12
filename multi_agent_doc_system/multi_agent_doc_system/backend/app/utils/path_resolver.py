import os
import zipfile

def resolve_repo_path(path):

    # unzip if needed
    if path.endswith(".zip"):
        extracted = path.replace(".zip", "")
        with zipfile.ZipFile(path, 'r') as z:
            z.extractall(extracted)
        path = extracted

    best_root = None
    max_py_files = 0

    for root, dirs, files in os.walk(path):

        # ignore junk folders
        dirs[:] = [d for d in dirs if d not in ["venv", "__pycache__", ".git"]]

        py_count = len([f for f in files if f.endswith(".py")])

        if py_count > max_py_files:
            max_py_files = py_count
            best_root = root

    return best_root if best_root else path
