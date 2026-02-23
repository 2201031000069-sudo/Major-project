def clamp(v, lo=0, hi=1):
    return max(lo, min(v, hi))

def normalize_popularity(p):
    return clamp(p / 20)

def normalize_density(d):
    if d == 0:
        return 0
    if 1 <= d <= 4:
        return 1
    if d < 1:
        return d
    return 4 / d

def score_repo(features: dict):

    doc_score = features["doc_quality_score"] / 100
    test_ratio = clamp(features["test_ratio"])
    docstring_ratio = clamp(features["docstring_ratio"])
    pop = normalize_popularity(features["popularity_score"])
    size = clamp(features["project_size_score"] / 10)
    lang_focus = clamp(features["language_focus"])
    density = normalize_density(features["code_density"])

    score = (
        doc_score * 25 +
        test_ratio * 15 +
        docstring_ratio * 15 +
        pop * 10 +
        size * 10 +
        lang_focus * 5 +
        density * 10 +
        (features["functions"] > 0) * 5 +
        (features["classes"] > 0) * 5
    )

    return round(score, 2)

def grade_repo(score):

    if score >= 85:
        return "A"
    if score >= 70:
        return "B"
    if score >= 55:
        return "C"
    if score >= 40:
        return "D"
    return "E"