# AI-Based Proctoring System

This repository hosts an end-to-end automated proctoring platform that combines computer vision, audio analysis, machine learning, and real-time communication layers to monitor remote exams.

## Initial Structure
- `backend/`: Flask APIs, WebRTC signaling, proctoring orchestration.
- `frontend/`: Next.js examiner & candidate portals.
- `models/`: YOLOv8, gaze, audio models and training scripts.
- `data/`: Sample datasets, annotations, and synthetic generators.
- `docs/`: Architecture notes, protocols, and research references.

## Next Steps
1. Define detailed requirements & risk categories.
2. Stand up Flask service skeleton with authentication.
3. Bootstrap Next.js dashboard with WebRTC session bootstrap UI.
4. Integrate baseline face detection (YOLOv8) & gaze tracking pipelines.
5. Implement scoring engine and reporting workflows.
