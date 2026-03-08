from fastapi import APIRouter
from fastapi.responses import StreamingResponse
from app.services.repo_fetcher import fetch_repo_deep
from app.services.dashboard_builder import build_dashboard
from app.services.pdf_report import build_pdf

router = APIRouter()

@router.get("/pdf/{owner}/{repo}")
def pdf_report(owner: str, repo: str):
    repo_data = fetch_repo_deep(owner, repo)
    dash = build_dashboard(repo_data)

    pdf = build_pdf(repo_data, dash)

    return StreamingResponse(
        pdf,
        media_type="application/pdf",
        headers={"Content-Disposition": "attachment; filename=report.pdf"}
    ) 