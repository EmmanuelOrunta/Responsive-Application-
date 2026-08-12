# ResearchLens AI — Project Context

## Problem
Students and researchers spend significant time finding, organizing, and synthesizing literature.

## Goal
Build a local, AI-assisted research workspace that helps users:

Find -> Save -> Understand -> Compare -> Ask -> Identify Potential Gaps

## MVP Features
1. Authentication (register/login/logout)
2. Research projects
3. Academic paper discovery (Semantic Scholar / OpenAlex)
4. Saved paper management
5. AI paper analysis
6. Literature matrix
7. Ask Your Literature (RAG + evidence)
8. Potential research gap detection

## Sprint Plan
- Sprint 1: Foundation and authentication
- Sprint 2: Academic research discovery
- Sprint 3: AI paper analysis
- Sprint 4: Research intelligence (RAG, comparison, gaps)
- Sprint 5: Integration, testing, final demo

## Architecture Direction
- Streamlit UI + Python logic
- SQLite for local persistence
- External APIs for literature and AI
- Optional demo mode dataset for offline reliability

## Non-Goals
- No production deployment
- No custom model training
- No replacing academic judgment
