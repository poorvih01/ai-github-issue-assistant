AI-Powered GitHub Issue Assistant
An AI-powered tool that analyzes GitHub issues and generates structured insights such as issue summary, classification, priority, suggested labels, and potential impact.

Problem Statement
Open-source repositories receive a large number of GitHub issues, making it difficult for maintainers to triage them efficiently.
This project automates the initial analysis of GitHub issues using an LLM to assist maintainers with faster prioritization and categorization.

Features
Fetches GitHub issue data using the GitHub REST API
Uses an LLM (OpenAI) to analyze issue content
Generates AI-driven structured JSON output
Simple UI for testing using Streamlit
Clean backend API using FastAPI

AI-Generated Output Format
{
  "summary": "One-sentence summary of the issue",
  "type": "bug | feature_request | documentation | question | other",
  "priority_score": "1–5 with a short justification",
  "suggested_labels": ["label1", "label2"],
  "potential_impact": "Brief description of impact if unresolved"
}

Tech Stack
Backend: FastAPI
Frontend: Streamlit
AI Model: OpenAI (gpt-4o-mini)
APIs: GitHub REST API
Language: Python

Project Structure
ai-github-issue-assistant/
│
├── backend/
│   ├── main.py
│   ├── ai_service.py
│   ├── github_utils.py
│   └── __init__.py
│
├── frontend/
│   └── app.py
│
├── .env
├── requirements.txt
└── README.md

How to Run the Project
1. Install Dependencies
pip install -r requirements.txt
2. Start Backend (FastAPI)
cd backend
uvicorn main:app --reload
3. Start Frontend (Streamlit)
cd frontend
streamlit run app.py
Example Test Input
Repository URL
https://github.com/facebook/react
Issue Number
1
Example Output:
{
  "summary": "Tests fail due to shared iframe state between test cases",
  "type": "bug",
  "priority_score": "2 – Affects test reliability but not production users",
  "suggested_labels": ["testing", "bug", "iframe"],
  "potential_impact": "Unreliable tests may hide real regressions"
}

License
This project is for evaluation purposes as part of the Seedling Labs internship assignment.