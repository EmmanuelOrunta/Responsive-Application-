from __future__ import annotations

from sqlalchemy import select

from services.database_service import ResearchProject


def create_project(
    session,
    user_id: int,
    title: str,
    research_question: str,
    research_field: str,
    keywords: str,
) -> tuple[bool, str]:
    clean_title = title.strip()
    if not clean_title:
        return False, "Project title is required."

    project = ResearchProject(
        user_id=user_id,
        title=clean_title,
        research_question=research_question.strip(),
        research_field=research_field.strip(),
        keywords=keywords.strip(),
    )
    session.add(project)
    session.commit()
    return True, "Project created."


def list_projects_for_user(session, user_id: int) -> list[ResearchProject]:
    result = session.scalars(
        select(ResearchProject)
        .where(ResearchProject.user_id == user_id)
        .order_by(ResearchProject.created_at.desc(), ResearchProject.id.desc())
    )
    return list(result)
