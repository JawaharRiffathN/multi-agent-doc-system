import os
import ast

def chunk_python_code(file_path):
    """
    Break Python file into structured chunks:
    - functions
    - classes
    - imports
    """

    with open(file_path, "r", encoding="utf-8") as f:
        code = f.read()

    try:
        tree = ast.parse(code)
    except:
        return []

    chunks = []

    for node in ast.walk(tree):

        # FUNCTIONS
        if isinstance(node, ast.FunctionDef):
            chunks.append({
                "type": "function",
                "name": node.name,
                "start_line": node.lineno,
                "end_line": getattr(node, "end_lineno", None),
            })

        # CLASSES
        elif isinstance(node, ast.ClassDef):
            chunks.append({
                "type": "class",
                "name": node.name,
                "start_line": node.lineno,
                "end_line": getattr(node, "end_lineno", None),
            })

    return chunks







