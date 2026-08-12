from __future__ import annotations

import streamlit as st


def render_dashboard(user_name: str, projects_count: int) -> None:
    st.title("Dashboard")
    st.write(f"Welcome, **{user_name}**.")

    col1, col2 = st.columns(2)
    col1.metric("Research Projects", projects_count)
    col2.metric("Saved Papers", 0)

    st.subheader("Sprint 1 Progress")
    st.markdown(
        """
        - [x] Registration
        - [x] Login / Logout
        - [x] Dashboard
        - [x] Research Project Creation
        - [ ] Academic search integration (Sprint 2)
        - [ ] AI analysis and RAG (Sprints 3-4)
        """
    )

    st.info(
        "Next milestone: connect Semantic Scholar/OpenAlex for paper discovery and save papers to projects."
    )
