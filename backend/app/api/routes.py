from flask import Blueprint, abort, jsonify, request
from sqlalchemy import func, select

from ..db import get_session
from ..models.entities import ExamSession, ProctorEvent
from ..services.detectors import vision_detector
from ..utils.serializers import event_to_dict, session_to_dict

api_bp = Blueprint("api", __name__)


@api_bp.get("/risk")
def get_risk_summary():
    session = get_session()
    try:
        total_sessions = session.scalar(select(func.count(ExamSession.id))) or 0
        avg_risk = session.scalar(select(func.avg(ExamSession.risk_score))) or 0.0
        high_risk = (
            session.scalar(
                select(func.count(ExamSession.id)).where(ExamSession.risk_score >= 0.7)
            )
            or 0
        )
        return jsonify(
            {
                "sessions_observed": total_sessions,
                "average_risk_score": round(float(avg_risk), 2),
                "high_risk_sessions": high_risk,
            }
        )
    finally:
        session.close()


@api_bp.post("/events")
def ingest_event():
    event = request.json or {}
    # TODO: persist event and run detectors
    return jsonify({"status": "accepted", "event": event}), 202


@api_bp.post("/detect/frame")
def detect_frame():
    if "frame" not in request.files:
        abort(400, description="Provide a form-data file field named 'frame'")

    frame_file = request.files["frame"]
    detections = vision_detector.predict(frame_file.read())
    response = [
        {
            "label": det.label,
            "confidence": round(det.confidence, 3),
            "bbox": det.bbox,
        }
        for det in detections
    ]
    has_phone = any(det["label"] == "cell phone" for det in response)
    risk_hint = 0.8 if has_phone else (0.4 if response else 0.05)
    return jsonify({"detections": response, "risk_hint": risk_hint})


@api_bp.get("/sessions")
def list_sessions():
    session = get_session()
    try:
        items = session.scalars(select(ExamSession).order_by(ExamSession.start_time.desc())).all()
        payload = [session_to_dict(item) for item in items]
        return jsonify({"sessions": payload})
    finally:
        session.close()


@api_bp.get("/sessions/<int:session_id>")
def get_session_detail(session_id: int):
    session = get_session()
    try:
        result = session.get(ExamSession, session_id)
        if not result:
            abort(404, description="Session not found")
        events = (
            session.scalars(
                select(ProctorEvent)
                .where(ProctorEvent.session_id == session_id)
                .order_by(ProctorEvent.created_at.desc())
            ).all()
        )
        payload = session_to_dict(result)
        payload["events"] = [event_to_dict(evt) for evt in events]
        return jsonify(payload)
    finally:
        session.close()
