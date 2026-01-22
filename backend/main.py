from fastapi import FastAPI, Query
from github_utils import fetch_github_issue
from ai_service import analyze_issue_with_ai

app = FastAPI()

@app.get("/analyze")
def analyze(
    repo_url: str = Query(..., description="GitHub repository URL"),
    issue_number: int = Query(..., description="GitHub issue number")
):
    issue = fetch_github_issue(repo_url, issue_number)

    ai_result = analyze_issue_with_ai(
        issue_title=issue["title"],
        issue_body=issue["body"]
    )

    return ai_result
