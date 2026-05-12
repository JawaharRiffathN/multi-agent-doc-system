import os
import zipfile


def repo_agent(path):

    print("SCANNING ORIGINAL PATH:", path)

    # If zip, extract first
    if path.endswith(".zip"):
        extracted_path = path.replace(".zip", "")

        with zipfile.ZipFile(path, "r") as zip_ref:
            zip_ref.extractall(extracted_path)

        path = extracted_path

    print("USING ROOT:", path)

    python_files = []

    for root, dirs, files in os.walk(path):
        print("CURRENT DIR:", root)

        for file in files:
            print("FOUND:", file)

            if file.endswith(".py"):
                python_files.append(
                    os.path.join(root, file)
                )

    return {
        "files": len(python_files),
        "python_files": python_files
    }
