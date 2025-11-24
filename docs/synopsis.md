# AI-Based Proctoring System — Synopsis

## Problem Context
Remote assessments lack the trusted supervision of traditional exam halls. Candidates can exploit blind spots—impersonation, secondary devices, external prompts—while human invigilators struggle to monitor multiple streams in real time. Institutions therefore need an affordable, privacy-aware layer that automates anomaly detection without disrupting genuine test-takers.

## Proposed Solution
The AI-Based Proctoring System combines computer vision, audio analytics, and interaction telemetry to flag suspicious behavior continuously. A lightweight capture client streams webcam, microphone, and browser events to a Flask backend that orchestrates YOLOv8-based vision models, gaze tracking, voice-activity detection, and tab-switch monitors. Results use a rule-driven scoring engine to produce a transparent risk metric, which in turn populates a Next.js dashboard for live invigilation and post-exam reviews.

## Expected Impact
- **Fairness:** Uniform, always-on scrutiny reduces bias and ensures each candidate faces the same detection criteria.
- **Scalability:** A single proctor can triage dozens of sessions through condensed risk summaries.
- **Auditability:** Detailed event logs with timestamps, bounding boxes, and audio confidence values simplify appeals.
- **Extensibility:** Modular detectors (face match, phone detection, speech commands) allow rapid adoption of new policies.

## Key Features
1. **Vision Intelligence**
   - YOLOv8 face/phone detection, gaze deviation estimation, multiple-face alerts.
   - Pose heuristics to spot frequent screen departures.
2. **Audio Intelligence**
   - WebRTC-VAD + spectral anomaly checks for background voices or keywords.
3. **Interaction Monitoring**
   - Browser tab change hooks, clipboard use, and keyboard bursts.
4. **Risk Scoring & Reporting**
   - Weighted features aggregated into a 0–1 score with severity bands (low, medium, high).
   - Auto-generated PDF/CSV reports scoped per session or cohort.

## Implementation Snapshot
- **Backend:** Flask, SQLAlchemy, Ultralytics YOLOv8, Torch, OpenCV, dlib, WebRTC-VAD.
- **Frontend:** Next.js 14, React 18, Tailwind-inspired bright theme.
- **Persistence:** SQLite prototype with migration path to PostgreSQL + object storage.
- **Deployment Targets:** Dockerized microservices deployable on campus servers or managed clouds.

## Roadmap Highlights
| Phase | Deliverables |
|-------|--------------|
| Prototype | Local Flask/Next.js stack, seeded data, manual uploads for detection |
| Alpha | Real-time WebRTC streaming, JWT-secured APIs, baseline risk scoring |
| Beta | Adaptive models, real-time notifications, batch reporting |
| Production | Multi-tenant support, RBAC, continuous model monitoring |

## Ethical Safeguards
- Informed consent and exam-specific privacy policies.
- Configurable retention windows and encryption at rest.
- Bias audits for demographic fairness in detection thresholds.

## Conclusion
By combining accessible open-source ML models with thoughtful UX and compliance guardrails, the system delivers a compelling middle ground between manual invigilation and full automation—suitable for college deployments that demand both rigor and affordability.

