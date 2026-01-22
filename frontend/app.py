import streamlit as st
import requests

st.title("AI GitHub Issue Assistant")

repo_url = st.text_input("GitHub Repository URL")
issue_number = st.number_input("Issue Number", min_value=1, step=1)

if st.button("Analyze Issue"):
    with st.spinner("Analyzing issue..."):
        response = requests.get(
            "http://127.0.0.1:8000/analyze",
            params={
                "repo_url": repo_url,
                "issue_number": issue_number
            }
        )

        if response.status_code == 200:
            result = response.json()

            # Display JSON nicely
            st.subheader("AI Analysis (JSON)")
            st.json(result)

            # Copy JSON 
            st.subheader("Copy Result")
            st.code(result, language="json")

            st.caption("⬆️ You can select and copy the JSON above for reuse.")

        else:
            st.error("❌ Failed to analyze issue. Please check inputs.")
