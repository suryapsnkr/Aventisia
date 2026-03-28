from fastapi import APIRouter
from app.services.github_service import get_repos, get_issues, create_issue

router = APIRouter()

@router.get("/repos")
def fetch_repos():
    return get_repos()

@router.get("/issues")
def fetch_issues(owner: str, repo: str):
    return get_issues(owner, repo)

@router.post("/issues")
def add_issue(data: dict):
    return create_issue(
        data["owner"],
        data["repo"],
        data["title"],
        data["body"]
    )