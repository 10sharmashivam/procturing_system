"""ORM entities for the AI proctoring backend."""
from __future__ import annotations

from datetime import datetime, timedelta
from typing import Optional

from sqlalchemy import DateTime, Float, ForeignKey, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from ..db import Base


class Candidate(Base):
    __tablename__ = "candidates"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(120), nullable=False)
    email: Mapped[str] = mapped_column(String(200), nullable=False, unique=True)

    sessions: Mapped[list["ExamSession"]] = relationship(
        back_populates="candidate", cascade="all, delete-orphan"
    )

    def __repr__(self) -> str:  # pragma: no cover
        return f"<Candidate {self.email}>"


class ExamSession(Base):
    __tablename__ = "exam_sessions"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    candidate_id: Mapped[int] = mapped_column(ForeignKey("candidates.id"), nullable=False)
    exam_name: Mapped[str] = mapped_column(String(200), nullable=False)
    start_time: Mapped[datetime] = mapped_column(DateTime, nullable=False)
    end_time: Mapped[datetime | None] = mapped_column(DateTime)
    risk_score: Mapped[float] = mapped_column(Float, default=0.0)

    candidate: Mapped[Candidate] = relationship(back_populates="sessions")
    events: Mapped[list["ProctorEvent"]] = relationship(
        back_populates="session", cascade="all, delete-orphan"
    )


class ProctorEvent(Base):
    __tablename__ = "proctor_events"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    session_id: Mapped[int] = mapped_column(ForeignKey("exam_sessions.id"), nullable=False)
    event_type: Mapped[str] = mapped_column(String(80), nullable=False)
    confidence: Mapped[float] = mapped_column(Float, default=0.0)
    note: Mapped[Optional[str]] = mapped_column(String(255))
    metadata: Mapped[Optional[str]] = mapped_column(Text)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    session: Mapped[ExamSession] = relationship(back_populates="events")


def build_dummy_sessions() -> list[ExamSession]:
    """Fabricate a few exam sessions with events for local testing."""
    now = datetime.utcnow()
    alice = Candidate(name="Alice Johnson", email="alice@example.com")
    bob = Candidate(name="Bob Singh", email="bob@example.com")

    session_a = ExamSession(
        candidate=alice,
        exam_name="Data Science 101",
        start_time=now - timedelta(hours=1, minutes=15),
        end_time=None,
        risk_score=0.35,
    )
    session_b = ExamSession(
        candidate=bob,
        exam_name="Linear Algebra Final",
        start_time=now - timedelta(hours=2),
        end_time=now - timedelta(minutes=30),
        risk_score=0.12,
    )

    session_a.events.extend(
        [
            ProctorEvent(
                event_type="face_mismatch",
                confidence=0.78,
                note="Detected secondary profile",
                metadata='{"faces_detected":2}',
            ),
            ProctorEvent(
                event_type="eye_gaze",
                confidence=0.65,
                note="Frequent gaze deviations",
            ),
        ]
    )

    session_b.events.append(
        ProctorEvent(
            event_type="tab_switch",
            confidence=0.42,
            note="OS level context change",
        )
    )

    return [session_a, session_b]

