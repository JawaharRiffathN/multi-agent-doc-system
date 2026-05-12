import ast


def api_agent(file_paths):
    apis = []

    for file in file_paths:
        with open(file, "r", encoding="utf-8") as f:
            tree = ast.parse(f.read())

        for node in ast.walk(tree):

            # only function definitions
            if isinstance(node, ast.FunctionDef):

                for decorator in node.decorator_list:

                    # handles @app.get("/users")
                    if isinstance(decorator, ast.Call):

                        # check first argument
                        if decorator.args:

                            first_arg = decorator.args[0]

                            # Python 3.8+
                            if isinstance(first_arg, ast.Constant):
                                apis.append(first_arg.value)

                            # older style fallback
                            elif isinstance(first_arg, ast.Str):
                                apis.append(first_arg.s)

    return apis
