def build_dashboard(repo_data: dict):

    f = repo_data["features"]
    code = repo_data["code_stats"]
    readme = repo_data["readme_analysis"]

    breakdown = {
        "documentation": f["doc_quality_score"],
        "testing": round(f["test_ratio"] * 100, 1),
        "code_docs": round(f["docstring_ratio"] * 100, 1),
        "popularity": f["popularity_score"],
        "project_size": f["project_size_score"] * 10,
        "language_focus": round(f["language_focus"] * 100, 1)
    }

    risks = []

    if f["docstring_ratio"] < 0.15:
        risks.append("Low code documentation")

    if f["test_ratio"] < 0.1:
        risks.append("Low test coverage")

    if readme["readme_score"] < 40:
        risks.append("Weak README")

    if code["todos"] > 0:
        risks.append("Pending TODOs")

    repo_card = {
        "score": repo_data["repo_score"],
        "grade": repo_data["repo_grade"],
        "functions": code["functions"],
        "classes": code["classes"],
        "files": repo_data["file_stats"]["total_files"],
        "contributors": repo_data["contributors"]
    }

    return {
        "repo": repo_data["name"],
        "score": repo_data["repo_score"],
        "grade": repo_data["repo_grade"],
        "breakdown": breakdown,
        "risks": risks,
        "repo_card": repo_card
    }