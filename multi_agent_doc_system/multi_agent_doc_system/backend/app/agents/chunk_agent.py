import ast


def chunk_agent(file_paths):

    chunks = []

    for file in file_paths:

        with open(file, "r", encoding="utf-8") as f:
            content = f.read()

        tree = ast.parse(content)

        lines = content.splitlines()

        for node in ast.walk(tree):

            if isinstance(node, ast.FunctionDef):

                start = node.lineno - 1
                end = node.end_lineno

                chunk = "\n".join(lines[start:end])

                chunks.append(chunk)

    return {
        "chunks": chunks
    }
