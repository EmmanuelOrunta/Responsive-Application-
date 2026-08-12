from __future__ import annotations

import streamlit as st

from services import project_service


def render_projects_page(session, user_id: int) -> None:
    st.title("Research Projects")

    with st.form("create_project_form", clear_on_submit=True):
        st.subheader("Create Project")
        title = st.text_input("Project title", placeholder="Impact of Generative AI on Student Learning")
        research_question = st.text_area(
            "Research question",
            placeholder="How does generative AI affect university student learning outcomes?",
        )
        research_field = st.text_input("Research field", placeholder="Education")
        keywords = st.text_input("Keywords", placeholder="Generative AI, ChatGPT, Higher Education")
        submit = st.form_submit_button("Create project")

        if submit:
            success, message = project_service.create_project(
                session=session,
                user_id=user_id,
                title=title,
                research_question=research_question,
                research_field=research_field,
                keywords=keywords,
            )
            if success:
                st.success(message)
            else:
                st.error(message)

    st.subheader("My Projects")
    projects = project_service.list_projects_for_user(session, user_id)
    if not projects:
        st.caption("No projects yet. Create your first project above.")
        return

    for project in projects:
        with st.expander(project.title):
            st.write(f"**Field:** {project.research_field or 'Not set'}")
            st.write(f"**Question:** {project.research_question or 'Not set'}")
            st.write(f"**Keywords:** {project.keywords or 'Not set'}")
