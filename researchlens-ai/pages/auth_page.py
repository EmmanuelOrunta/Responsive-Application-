from __future__ import annotations

import streamlit as st

from services import auth_service


def render_auth_page(session):
    st.title("ResearchLens AI")
    st.caption("Sprint 1 prototype: authentication, dashboard, and project setup.")

    login_tab, register_tab = st.tabs(["Login", "Register"])

    with login_tab:
        with st.form("login_form"):
            email = st.text_input("Email", placeholder="you@example.com")
            password = st.text_input("Password", type="password")
            submit_login = st.form_submit_button("Login")

            if submit_login:
                user = auth_service.authenticate_user(session, email, password)
                if user:
                    st.success("Login successful.")
                    return user
                st.error("Invalid email or password.")

    with register_tab:
        with st.form("register_form"):
            name = st.text_input("Full name", placeholder="Jane Student")
            email = st.text_input("Email", placeholder="you@example.com")
            password = st.text_input("Password", type="password")
            submit_register = st.form_submit_button("Create account")

            if submit_register:
                success, message = auth_service.register_user(session, name, email, password)
                if success:
                    st.success(message)
                else:
                    st.error(message)

    return None
