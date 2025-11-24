# AI-Based Proctoring System — Comprehensive Report

## 1. Introduction

High-stakes online examinations demand the same integrity guarantees traditionally delivered inside supervised classrooms. Manual remote invigilation strains human attention, while purely automated solutions risk missing nuanced behaviors. This project bridges that gap through an AI-first, human-in-the-loop platform that continuously analyzes live exam feeds, issues transparent risk scores, and archives defensible evidence for post-exam audits.

## 2. Objectives
1. Detect suspicious activities such as multiple faces, device usage, recurrent gaze shifts, tab switching, and abnormal audio patterns.
2. Deliver a real-time dashboard for proctors with actionable, color-coded signals.
3. Generate standardized post-exam reports summarizing risk trajectories and evidence snapshots.
4. Provide a modular architecture that can integrate emerging detection models without redesigning the platform.
5. Uphold privacy and fairness requirements for institutional adoption.

## 3. System Overview

### 3.1 Capture Layer
- Candidate browser runs a React/Next.js client embedding WebRTC for video/audio capture and system telemetry (focus events, clipboard activity, keyboard bursts).
- Data is encrypted in transit and transmitted to the backend’s ingestion endpoints.

### 3.2 Backend Services
- **API Gateway (Flask):** Manages authentication, session lifecycle, and REST/websocket channels.
- **Inference Workers:** Host YOLOv8 detectors for multi-face and phone detection, dlib/Mediapipe modules for gaze, and WebRTC-VAD plus spectral features for audio anomalies.
- **Scoring Engine:** Normalizes detector outputs into a feature vector, applies rule weights, and emits rolling risk scores and alerts.
- **Report Generator:** Collates structured events, attaches thumbnails/audio snippets, and renders PDF/CSV exports.

### 3.3 Frontend Dashboard
- Day-themed Next.js UI geared for proctors: risk overview cards, session table, event timeline, and evidence preview modal.
- Live updates through SSE/WebSockets (future phase) ensuring sub-second alerting.

## 4. Detailed Module Descriptions

| Module | Responsibilities | Key Technologies |
|--------|------------------|------------------|
| Capture Client | WebRTC capture, telemetry hooks, consent prompts | Next.js, WebRTC, MediaDevices API |
| API Layer | Auth, rate limiting, storage abstraction | Flask 3, SQLAlchemy, OAuth/JWT |
| Vision Pipeline | Multiple-face, phone, gaze, pose detection | Ultralytics YOLOv8, Torch, OpenCV, dlib |
| Audio Pipeline | Voice activity detection, keyword spotting | WebRTC VAD, Librosa, TensorFlow Lite |
| Scoring & Rules | Feature weighting, escalation policies | Python, Pydantic, rule engine |
| Dashboard & Reports | Visualization, downloads, audit trails | React, Charts.js, pdfmake |

## 5. Data Flow
1. Candidate joins exam; browser obtains consent and initializes WebRTC streams.
2. Streams hit the ingestion API; frames/audio chunks are queued for inference microservices.
3. Vision/audio detectors tag events with timestamps, confidence scores, and metadata.
4. Scoring engine aggregates these events into per-session risk scores stored in SQLite/PostgreSQL.
5. Frontend polls (or subscribes) to the backend for session updates; proctors inspect alerts.
6. Upon exam completion, a final risk summary and evidence bundle are generated for archival.

## 6. Database Schema (Prototype)
- `candidates(id, name, email)`
- `exam_sessions(id, candidate_id, exam_name, start_time, end_time, risk_score)`
- `proctor_events(id, session_id, event_type, confidence, note, metadata, created_at)`
- `media_artifacts(id, event_id, blob_url, artifact_type)` *(planned)*

## 7. Risk Scoring Methodology
| Feature | Description | Weight |
|---------|-------------|--------|
| Multi-face detection | Number of unique faces per frame over window | 0.30 |
| Phone / secondary device | YOLO detections of phones/tablets/laptops | 0.25 |
| Gaze deviation | Consecutive frames looking away > threshold | 0.15 |
| Tab switching | OS / browser focus losses | 0.10 |
| Audio anomaly | External voices or keywords | 0.15 |
| User feedback | Manual proctor flags | 0.05 |

Scores map to severity bands:
- 0.00–0.29: **Low**
- 0.30–0.59: **Medium**
- 0.60–1.00: **High** (auto-escalation)

## 8. Security and Compliance
- TLS for all client-server communication.
- JWT-based proctor authentication with role-based access control.
- Rotating keys for storage encryption; audit logging of admin actions.
- Configurable retention policies and data anonymization for analytics use.
- Periodic bias testing on detection models with human review loops.

## 9. Testing Strategy
- **Unit Tests:** Detector wrappers, scoring logic, REST endpoints.
- **Integration Tests:** Simulated exam streams verifying cross-service workflows.
- **Performance Tests:** Load testing ingestion APIs with multiple concurrent sessions.
- **User Acceptance Tests:** UX validation with faculty/proctor feedback.

## 10. Deployment Blueprint
1. Containerize backend components (Flask API, inference workers) with GPU support where available.
2. Deploy on Kubernetes or Docker Compose; use message queues (Redis/NATS) for event streaming.
3. Attach managed PostgreSQL and object storage for persistence.
4. Configure CDN-backed hosting for the Next.js dashboard.
5. Instrument observability stack (Prometheus + Grafana) for latency and model metrics.

## 11. Future Enhancements
- Real-time deepfake/face-match verification.
- Adaptive thresholds via reinforcement learning on post-exam labels.
- Voice biometrics and contextual NLP for spoken keywords.
- Cross-platform desktop guardian app to harden telemetry capture.
- Privacy-preserving federated updates for model improvements.

## 12. Conclusion
The AI-Based Proctoring System delivers a college-ready blueprint that merges open-source ML, web technologies, and ethical safeguards. It elevates trust in remote examinations by supplying granular detection signals, intuitive monitoring tools, and comprehensive reports—all while remaining extensible for future research contributions.

