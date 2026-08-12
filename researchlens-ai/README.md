# ResearchLens AI

ResearchLens AI is a locally hosted capstone prototype for academic literature discovery and analysis.

This Sprint 1 baseline provides:

- User registration
- User login/logout
- SQLite-backed storage
- Dashboard
- Research project creation and listing

## Tech Stack

- Python 3.10+
- Streamlit
- SQLite
- SQLAlchemy
- Passlib (bcrypt)

## Run Locally

1. Create and activate a virtual environment.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Run the app:

```bash
streamlit run app.py
```

4. Open:

```text
http://localhost:8501
```

## Current Scope (Sprint 1)

This repository intentionally focuses on foundation features first:

- Authentication
- Session handling
- Dashboard shell
- Research project management basics

Advanced features (API search, AI analysis, RAG, and research gap detection) are planned for later sprints.
