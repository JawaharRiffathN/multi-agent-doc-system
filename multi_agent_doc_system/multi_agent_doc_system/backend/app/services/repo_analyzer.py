import os
import ast

from app.services.chunker import chunk_python_code


# ---------------------------
# EXTRACT FUNCTIONS
# ---------------------------
def extract_functions(code):
    try:
        tree = ast.parse(code)
    except:
        return []

    return [
        node.name
        for node in ast.walk(tree)
        if isinstance(node, ast.FunctionDef)
    ]


# ---------------------------
# EXTRACT SIMPLE API ROUTES (basic pattern detection)
# ---------------------------
def extract_apis(code):
    apis = []

    if "@app.get" in code:
        apis.append({"method": "GET"})

    if "@app.post" in code:
        apis.append({"method": "POST"})

    if "@app.put" in code:
        apis.append({"method": "PUT"})

    if "@app.delete" in code:
        apis.append({"method": "DELETE"})

    return apis


# ---------------------------
# MAIN REPO ANALYZER
# ---------------------------
def analyze_repo(repo_path):

    functions = []
    apis = []
    chunks = []
    file_count = 0

    for root, dirs, files in os.walk(repo_path):

        # ignore unnecessary folders
        dirs[:] = [d for d in dirs if d not in ["venv", "__pycache__", ".git"]]

        for file in files:

            if file.endswith(".py"):

                file_count += 1
                file_path = os.path.join(root, file)

                try:
                    with open(file_path, "r", encoding="utf-8") as f:
                        code = f.read()

                    # FUNCTIONS
                    functions.extend(extract_functions(code))

                    # APIS
                    apis.extend(extract_apis(code))

                    # CHUNKING
                    file_chunks = chunk_python_code(file_path)
                    chunks.extend(file_chunks)

                except:
                    continue

    return {
        "repo_path": repo_path,
        "files_scanned": file_count,
        "functions": list(set(functions)),
        "apis": apis,
        "chunks": chunks,
        "api_count": len(apis),
        "function_count": len(functions),
        "summary": "Analysis completed successfully"
    }

