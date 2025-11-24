"""Serialization helpers for ORM entities."""
from __future__ import annotations

from ..models.entities import ExamSession, ProctorEvent


def session_to_dict(session: ExamSession) -> dict:
    return {
        "id": session.id,
        "candidate": {
            "id": session.candidate.id,
            "name": session.candidate.name,
            "email": session.candidate.email,
        },
        "exam_name": session.exam_name,
        "start_time": session.start_time.isoformat(),
        "end_time": session.end_time.isoformat() if session.end_time else None,
        "risk_score": session.risk_score,
        "event_count": len(session.events),
    }


def event_to_dict(event: ProctorEvent) -> dict:
    return {
        "id": event.id,
        "event_type": event.event_type,
        "confidence": event.confidence,
        "note": event.note,
        "metadata": event.metadata,
        "created_at": event.created_at.isoformat(),
    }

