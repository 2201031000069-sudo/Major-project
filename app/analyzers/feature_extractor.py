def safe_div(a, b):
    return a / b if b else 0

def extract_features(repo_data: dict):
    file_stats = repo_data.get("file_stats", {})
    code_stats = repo_data.get("code_stats", {})
    readme = repo_data.get("readme_analysis", {})

    total_files = file_stats.get("total_files", 0)
    py_files = file_stats.get("python", 0)

    functions = code_stats.get("functions", 0)
    classes = code_stats.get("classes", 0)
    docstrings = code_stats.get("docstrings", 0)

    test_ratio = safe_div(file_stats.get("tests", 0), total_files)
    docstring_ratio = safe_div(docstrings, functions + classes)
    code_density = safe_div(functions + classes, py_files)

    stars = repo_data.get("stars", 0)
    forks = repo_data.get("forks", 0)
    contributors = repo_data.get("contributors", 0)

    popularity_score = stars * 0.6 + forks * 0.3 + contributors * 2

    doc_score = readme.get("readme_score", 0)

    size_score = min(total_files / 50, 1) * 10

    langs = repo_data.get("languages", {})
    total_bytes = sum(langs.values()) if langs else 0
    primary_ratio = max(langs.values()) / total_bytes if total_bytes else 0

    features = {
        "popularity_score": round(popularity_score, 3),
        "doc_quality_score": round(doc_score, 3),
        "test_ratio": round(test_ratio, 3),
        "docstring_ratio": round(docstring_ratio, 3),
        "code_density": round(code_density, 3),
        "project_size_score": round(size_score, 3),
        "language_focus": round(primary_ratio, 3),
        "functions": functions,
        "classes": classes
    }

    return features