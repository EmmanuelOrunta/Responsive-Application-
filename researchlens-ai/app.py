from __future__ import annotations

import streamlit as st

from pages.auth_page import render_auth_page
from pages.dashboard_page import render_dashboard
from pages.projects_page import render_projects_page
from services import auth_service, project_service
from services.database_service import create_db_and_tables, get_session

st.set_page_config(page_title="ResearchLens AI", page_icon=":books:", layout="wide")


def _init_session_state() -> None:
    st.session_state.setdefault("current_user_id", None)


def main() -> None:
    _init_session_state()
    create_db_and_tables()

    session = get_session()
    try:
        user_id = st.session_state["current_user_id"]
        user = auth_service.get_user_by_id(session, user_id) if user_id else None

        if not user:
            logged_in_user = render_auth_page(session)
            if logged_in_user:
                st.session_state["current_user_id"] = logged_in_user.id
                st.rerun()
            return

        st.sidebar.title("ResearchLens AI")
        selected_page = st.sidebar.radio("Navigate", ["Dashboard", "Research Projects"])

        if st.sidebar.button("Logout"):
            st.session_state["current_user_id"] = None
            st.success("You have been logged out.")
            st.rerun()

        if selected_page == "Dashboard":
            projects = project_service.list_projects_for_user(session, user.id)
            render_dashboard(user.name, len(projects))
        else:
            render_projects_page(session, user.id)
    finally:
        session.close()


if __name__ == "__main__":
    main()
