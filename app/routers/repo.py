from fastapi import APIRouter, HTTPException
from app.services.repo_fetcher import get_user_repos, fetch_repo_deep

router = APIRouter()

@router.get("/repos/{username}")
def fetch_repos(username: str):
    data = get_user_repos(username)

    cleaned = []

    for repo in data:
        cleaned.append({
            "name": repo["name"],
            "full_name": repo["full_name"],
            "description": repo["description"],
            "language": repo["language"],
            "stars": repo["stargazers_count"],
            "forks": repo["forks_count"],
            "watchers": repo["watchers_count"],
            "size": repo["size"],
            "issues": repo["open_issues_count"],
            "updated": repo["updated_at"],
            "url": repo["html_url"]
        })

    return {
        "username": username,
        "repo_count": len(cleaned),
        "repos": cleaned
    }

@router.get("/repo-deep/{owner}/{repo}")
def repo_deep(owner: str, repo: str):
    return fetch_repo_deep(owner, repo)

@router.get("/repo-code/{owner}/{repo}")
def repo_code(owner: str, repo: str):
    details = fetch_repo_deep(owner, repo)
    return details["code_stats"]