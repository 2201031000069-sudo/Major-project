import os
import base64
import time
import requests
from dotenv import load_dotenv

from app.analyzers.code_analyzer import analyze_repo_code
from app.analyzers.readme_analyzer import analyze_readme
from app.analyzers.feature_extractor import extract_features
from app.ml.repo_scorer import score_repo, grade_repo
from app.ai.feedback_generator import generate_feedback

load_dotenv()

TOKEN = os.getenv("GITHUB_TOKEN")

HEADERS = {
    "Authorization": f"Bearer {TOKEN}",
    "Accept": "application/vnd.github+json"
}

CACHE = {}
CACHE_TTL = 3600

def gh_get(url):
    r = requests.get(url, headers=HEADERS, timeout=30)
    if r.status_code != 200:
        return None
    return r.json()

def get_repo_details(owner, repo):
    return gh_get(f"https://api.github.com/repos/{owner}/{repo}")

def get_languages(owner, repo):
    return gh_get(f"https://api.github.com/repos/{owner}/{repo}/languages") or {}

def get_contributors(owner, repo):
    data = gh_get(f"https://api.github.com/repos/{owner}/{repo}/contributors")
    return data or []

def get_repo_tree(owner, repo, branch):
    data = gh_get(
        f"https://api.github.com/repos/{owner}/{repo}/git/trees/{branch}?recursive=1"
    )
    return data.get("tree", []) if data else []

def get_readme(owner, repo):
    data = gh_get(f"https://api.github.com/repos/{owner}/{repo}/readme")
    if not data:
        return None
    return base64.b64decode(data["content"]).decode("utf-8")

def get_user_repos(username):
    return gh_get(f"https://api.github.com/users/{username}/repos") or []

def analyze_file_tree(tree):
    stats = {
        "total_files": 0,
        "python": 0,
        "js": 0,
        "tests": 0,
        "docs": 0
    }

    for item in tree:
        if item.get("type") == "blob":
            stats["total_files"] += 1
            path = item.get("path", "").lower()

            if path.endswith(".py"):
                stats["python"] += 1
            if path.endswith(".js"):
                stats["js"] += 1
            if "test" in path:
                stats["tests"] += 1
            if "docs" in path:
                stats["docs"] += 1

    return stats

def fetch_repo_deep(owner, repo):
    key = f"{owner}/{repo}"
    now = time.time()
    if key in CACHE:
        ts, data = CACHE[key]
        if now - ts < CACHE_TTL:
            print("⚡ CACHE HIT:", key)
            return data

    print("🚀 Deep analysis:", key)

    details = get_repo_details(owner, repo)
    if not details:
        return {"error": "Failed to fetch repository details"}

    branch = details.get("default_branch", "main")

    langs = get_languages(owner, repo)
    contribs = get_contributors(owner, repo)
    tree = get_repo_tree(owner, repo, branch)
    readme = get_readme(owner, repo)

    file_stats = analyze_file_tree(tree)
    readme_stats = analyze_readme(readme)
    code_stats = analyze_repo_code(owner, repo, tree)

    feature_vector = extract_features({
        "stars": details.get("stargazers_count", 0),
        "forks": details.get("forks_count", 0),
        "contributors": len(contribs),
        "languages": langs,
        "file_stats": file_stats,
        "code_stats": code_stats,
        "readme_analysis": readme_stats
    })

    repo_score = score_repo(feature_vector)
    repo_grade = grade_repo(repo_score)

    feedback = generate_feedback({
        "features": feature_vector,
        "repo_score": repo_score,
        "repo_grade": repo_grade,
        "code_stats": code_stats,
        "readme_analysis": readme_stats
    })

    result = {
        "name": repo,
        "description": details.get("description", ""),
        "stars": details.get("stargazers_count", 0),
        "forks": details.get("forks_count", 0),
        "languages": langs,
        "contributors": len(contribs),
        "readme_length": len(readme) if readme else 0,
        "readme_analysis": readme_stats,
        "file_stats": file_stats,
        "code_stats": code_stats,
        "features": feature_vector,
        "repo_score": repo_score,
        "repo_grade": repo_grade,
        "ai_feedback": feedback
    }

    CACHE[key] = (now, result)
    return result