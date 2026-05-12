import os

IGNORE_FOLDERS = ["venv", ".git", "pycache", "node_modules"]


def detect_framework(files):
    file_names = [os.path.basename(f).lower() for f in files]

    if "requirements.txt" in file_names:
        for f in files:
            if f.endswith("requirements.txt"):
                with open(f, "r", errors="ignore") as fp:
                    content = fp.read().lower()

                    if "fastapi" in content:
                        return "FastAPI"
                    if "django" in content:
                        return "Django"

    if "package.json" in file_names:
        return "Node/React"

    return "Unknown"


def scan_project(project_path):
    files_found = []

    for root, dirs, files in os.walk(project_path):
        dirs[:] = [d for d in dirs if d not in IGNORE_FOLDERS]

        for file in files:
            full_path = os.path.join(root, file)
            files_found.append(full_path)

    framework = detect_framework(files_found)

    return {
        "total_files": len(files_found),
        "framework": framework,
        "files": files_found
    }