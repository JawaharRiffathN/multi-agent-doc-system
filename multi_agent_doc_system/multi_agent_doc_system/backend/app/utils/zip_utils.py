import zipfile
import os

def extract_zip(zip_path):

    extract_dir = zip_path.replace(".zip", "")

    with zipfile.ZipFile(zip_path, 'r') as zip_ref:
        zip_ref.extractall(extract_dir)

    return extract_dir
