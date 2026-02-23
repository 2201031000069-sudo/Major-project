from fastapi import APIRouter
from app.services.repo_fetcher import fetch_repo_deep
from app.services.dashboard_builder import build_dashboard

router = APIRouter()

@router.get("/{owner}/{repo}")
def dashboard(owner: str, repo: str):
    data = fetch_repo_deep(owner, repo)
    return build_dashboard(data)