def generate_feedback(repo_data: dict):

    f = repo_data["features"]
    score = repo_data["repo_score"]
    grade = repo_data["repo_grade"]
    code = repo_data["code_stats"]
    readme = repo_data["readme_analysis"]["features"]

    strengths = []
    issues = []
    suggestions = []

    if f["test_ratio"] >= 0.25:
        strengths.append("Good test coverage detected")

    if f["language_focus"] >= 0.9:
        strengths.append("Project has clear language focus")

    if f["doc_quality_score"] >= 60:
        strengths.append("README documentation is fairly detailed")

    if code["classes"] > 5:
        strengths.append("Object-oriented design present")

    if f["docstring_ratio"] < 0.2:
        issues.append("Low docstring coverage inside code")
        suggestions.append("Add docstrings to functions and classes")

    if f["doc_quality_score"] < 50:
        issues.append("README documentation is weak")
        suggestions.append("Add usage, installation, and examples section")

    if f["popularity_score"] < 5:
        issues.append("Low community engagement")
        suggestions.append("Add project description and share repo")

    if code["todos"] > 0:
        issues.append("TODO/FIXME comments found")
        suggestions.append("Resolve pending TODO items")

    if code["functions"] == 0:
        issues.append("Very little executable code detected")
        suggestions.append("Add core implementation files")

    summary = (
        f"Repository scored {score}/100 with grade {grade}. "
        f"Contains {code['functions']} functions and {code['classes']} classes. "
        f"Documentation score is {f['doc_quality_score']}."
    )

    return {
        "summary": summary,
        "strengths": strengths,
        "issues": issues,
        "suggestions": suggestions
    }