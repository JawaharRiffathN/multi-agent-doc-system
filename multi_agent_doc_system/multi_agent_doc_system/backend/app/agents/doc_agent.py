import os


def doc_agent(repo, apis, functions):

    os.makedirs("output", exist_ok=True)

    report_path = "output/report.md"

    with open(report_path, "w", encoding="utf-8") as f:
        f.write("# Project Analysis Report\n\n")
        f.write(f"Total files: {repo['files']}\n\n")
        f.write(f"Total APIs: {len(apis)}\n\n")
        f.write(f"Total functions: {len(functions)}\n\n")

        f.write("## APIs\n")
        for api in apis:
            f.write(f"- {api}\n")

        f.write("\n## Functions\n")
        for func in functions:
            f.write(f"- {func}\n")

    return {
        "report_path": report_path
    }
