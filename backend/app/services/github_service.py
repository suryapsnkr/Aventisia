import requests
from app.config import GITHUB_TOKEN

BASE_URL = "https://api.github.com"

headers = {
    "Authorization": f"Bearer {GITHUB_TOKEN}"
}

def get_repos():
    res = requests.get(f"{BASE_URL}/user/repos", headers=headers)
    return res.json()

def get_issues(owner, repo):
    res = requests.get(f"{BASE_URL}/repos/{owner}/{repo}/issues", headers=headers)
    return res.json()

def create_issue(owner, repo, title, body):
    data = {
        "title": title,
        "body": body
    }
    res = requests.post(
        f"{BASE_URL}/repos/{owner}/{repo}/issues",
        json=data,
        headers=headers
    )
    return res.json()