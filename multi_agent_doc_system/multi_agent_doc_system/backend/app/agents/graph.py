from typing import TypedDict
from langgraph.graph import StateGraph, END
from app.models import User
import os
import ast
from dotenv import load_dotenv
from openai import OpenAI


# -----------------------------
# ENV SETUP
# -----------------------------
load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    raise ValueError("OPENAI_API_KEY not found in environment")

client = OpenAI(api_key=api_key)


# -----------------------------
# STATE
# -----------------------------
class GraphState(TypedDict):
    repo_path: str
    findings: dict
    summary: str


# -----------------------------
# READ REPO FILES (ONLY .py)
# -----------------------------
def read_repo_files(path):
    content = ""

    for root, dirs, files in os.walk(path):
        if "__pycache__" in root:
            continue

        for file in files:
            if file.endswith(".py"):
                file_path = os.path.join(root, file)

                try:
                    with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
                        content += "\n\n" + f.read()
                except:
                    pass

    return content


# -----------------------------
# FUNCTION DETECTION
# -----------------------------
def extract_functions(code):
    try:
        if not code.strip():
            return []

        tree = ast.parse(code)

        return [
            node.name
            for node in ast.walk(tree)
            if isinstance(node, ast.FunctionDef)
        ]

    except:
        return []


# -----------------------------
# API DETECTION (FASTAPI / FLASK / DJANGO BASIC)
# -----------------------------
def extract_apis(code):
    apis = []

    try:
        tree = ast.parse(code)
    except:
        return []

    for node in ast.walk(tree):

        if isinstance(node, ast.FunctionDef):

            api_info = {
                "function": node.name,
                "method": None,
                "path": None
            }

            for decorator in node.decorator_list:

                # @app.get("/path")
                if isinstance(decorator, ast.Call):

                    if hasattr(decorator.func, "attr"):
                        api_info["method"] = decorator.func.attr.upper()

                    if decorator.args:
                        try:
                            api_info["path"] = decorator.args[0].value
                        except:
                            api_info["path"] = None

                # @app.get
                elif isinstance(decorator, ast.Attribute):
                    api_info["method"] = decorator.attr.upper()

            if api_info["method"]:
                apis.append(api_info)

    return apis


# -----------------------------
# AGENT 1: REPO ANALYZER
# -----------------------------
def repo_agent(state):
    print("Repo Agent running...")

    repo_data = read_repo_files(state["repo_path"])

    # If no code found
    if not repo_data.strip():
        state["findings"] = {
            "functions": [],
            "apis": [],
            "api_count": 0,
            "function_count": 0,
            "summary": "No Python code found in repository"
        }
        return state

    # ANALYSIS
    functions = extract_functions(repo_data)
    apis = extract_apis(repo_data)

    # CLEAN OUTPUT (NO GPT TEXT)
    state["findings"] = {
        "functions": functions,
        "apis": apis,
        "api_count": len(apis),
        "function_count": len(functions),
        "summary": "Analysis completed successfully"
    }

    return state


# -----------------------------
# AGENT 2 (optional placeholder)
# -----------------------------
def api_agent(state):
    print("API Agent running...")
    return state


# -----------------------------
# AGENT 3
# -----------------------------
def summary_agent(state):
    print("Summary Agent running...")
    state["summary"] = "Project analysis completed"
    return state


# -----------------------------
# LANGGRAPH FLOW
# -----------------------------
builder = StateGraph(GraphState)

builder.add_node("repo_agent", repo_agent)
builder.add_node("api_agent", api_agent)
builder.add_node("summary_agent", summary_agent)

builder.set_entry_point("repo_agent")

builder.add_edge("repo_agent", "api_agent")
builder.add_edge("api_agent", "summary_agent")
builder.add_edge("summary_agent", END)

graph = builder.compile()
