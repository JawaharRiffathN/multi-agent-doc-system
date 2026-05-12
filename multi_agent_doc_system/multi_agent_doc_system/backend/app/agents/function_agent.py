import ast

def function_agent(file_paths):

    functions = []

    for file in file_paths:

        with open(file, "r", encoding="utf-8") as f:
            tree = ast.parse(f.read())

        for node in ast.walk(tree):
            if isinstance(node, ast.FunctionDef):
                functions.append(node.name)

    return functions