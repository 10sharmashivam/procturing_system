# Backend Service

Flask-based API layer offering:
- Real-time proctoring session management and scoring
- WebRTC signaling and websocket events
- ML inference endpoints for face, gaze, and audio checks

## Local setup
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e .[dev]
flask --app app.main run --debug
```

The first run creates `instance/proctor.db` (SQLite) and auto-seeds demo candidates,
sessions, and proctoring events. Re-run `flask --app app.main shell` if you want to
inspect the ORM objects manually.

## Sample endpoints
- `GET /healthz` – service heartbeat
- `GET /api/risk` – aggregate stats across sessions
- `GET /api/sessions` – list seeded sessions and summaries
- `GET /api/sessions/<id>` – detailed view including associated events
- `POST /api/detect/frame` – upload an exam frame (`multipart/form-data` with `frame=<image>`) to run YOLOv8n detections (`person`, `cell phone`, etc.) and receive a quick risk hint. The first call downloads the open-source weights automatically.
