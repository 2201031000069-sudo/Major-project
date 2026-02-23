import ast
import re
from app.utils.github_api import get_file_content

def analyze_python_code(code_text):
    result = {
        "functions": 0,
        "classes": 0,
        "docstrings": 0,
        "todos": 0
    }

    try:
        tree = ast.parse(code_text)

        for node in ast.walk(tree):
            if isinstance(node, ast.FunctionDef):
                result["functions"] += 1
                if ast.get_docstring(node):
                    result["docstrings"] += 1

            if isinstance(node, ast.ClassDef):
                result["classes"] += 1
                if ast.get_docstring(node):
                    result["docstrings"] += 1

    except:
        pass

    # TODO comments
    result["todos"] = len(re.findall(r"TODO|FIXME", code_text))

    return result

def analyze_repo_code(owner, repo, tree):
    totals = {
        "functions": 0,
        "classes": 0,
        "docstrings": 0,
        "todos": 0,
        "files_analyzed": 0
    }

    py_files = [
        f["path"]
        for f in tree
        if f["path"].endswith(".py")
    ][:25]

    for path in py_files:
        code = get_file_content(owner, repo, path)
        if not code:
            continue

        stats = analyze_python_code(code)

        for k in stats:
            totals[k] += stats[k]

        totals["files_analyzed"] += 1

    return totals