import os
import json
from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def analyze_issue_with_ai(issue_title: str, issue_body: str):
    prompt = f"""
You are an AI assistant helping engineers triage GitHub issues.

Analyze the following GitHub issue and return ONLY valid JSON
in the exact format below (no markdown, no explanation):

{{
  "summary": "One-sentence summary of the user's problem or request.",
  "type": "bug | feature_request | documentation | question | other",
  "priority_score": "1-5 with a short justification",
  "suggested_labels": ["label1", "label2", "label3"],
  "potential_impact": "Brief description of user impact"
}}

GitHub Issue:
Title: {issue_title}
Body: {issue_body}
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.2
    )

    # Parse AI JSON safely
    ai_text = response.choices[0].message.content.strip()
    return json.loads(ai_text)
