import re

SECTION_PATTERNS = {
    "installation": r"(install|setup|getting started)",
    "usage": r"(usage|how to use|example)",
    "api": r"(api|endpoint|route)",
    "contributing": r"(contribut)",
    "license": r"(license)"
}

def analyze_readme(text: str):
    if not text:
        return {
            "readme_score": 0,
            "features": {}
        }

    lower = text.lower()

    features = {}

    features["length"] = len(text)

    section_hits = 0
    for name, pattern in SECTION_PATTERNS.items():
        found = bool(re.search(pattern, lower))
        features[f"has_{name}"] = int(found)
        if found:
            section_hits += 1

    features["code_blocks"] = len(re.findall(r"```", text)) // 2
    features["links"] = len(re.findall(r"https?://", text))
    features["badges"] = len(re.findall(r"!\[.*\]\(.*\)", text))
    features["headings"] = len(re.findall(r"^#+ ", text, re.MULTILINE))

    score = 0

    score += min(features["length"] / 1000, 1) * 20
    score += (section_hits / len(SECTION_PATTERNS)) * 30
    score += min(features["headings"] / 5, 1) * 15
    score += min(features["code_blocks"] / 3, 1) * 15
    score += min(features["links"] / 5, 1) * 10
    score += min(features["badges"] / 3, 1) * 10

    return {
        "readme_score": round(score, 2),
        "features": features
    }