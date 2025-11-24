"""Utility helpers to populate the database with dummy data."""
from __future__ import annotations

from sqlalchemy import select

from ..db import get_session
from ..models.entities import ExamSession, build_dummy_sessions


def ensure_seed_data() -> None:
    """Insert demo rows if the database is empty."""
    session = get_session()
    try:
        existing = session.scalars(select(ExamSession).limit(1)).first()
        if existing:
            return

        for sample in build_dummy_sessions():
            session.add(sample)
        session.commit()
    finally:
        session.close()

