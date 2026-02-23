from fastapi import FastAPI
from app.routers import repo, dashboard, report
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="GitHub Repository Fetcher API",
    description="API to fetch GitHub repository information",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

@app.get("/")
def read_root():
    return {
        "message": "Welcome to GitHub Repository Fetcher API",
        }

app.include_router(repo.router, prefix="/api", tags=["Repositories"])
app.include_router(dashboard.router, prefix="/api/dashboard", tags=["Dashboard"])
app.include_router(report.router, prefix="/api", tags=["Report"])