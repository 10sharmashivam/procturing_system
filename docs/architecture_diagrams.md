# AI-Based Proctoring System — Architecture Diagrams

## 1. High-Level Component Diagram
```
┌────────────────────┐       ┌─────────────────────┐
│ Candidate Browser  │       │ Proctor Dashboard   │
│ (Next.js Client)   │       │ (Next.js Client)    │
└────────┬───────────┘       └──────────┬──────────┘
         │ WebRTC / HTTPS                       │ HTTPS (REST/WebSocket)
         │                                      │
         ▼                                      ▼
┌────────────────────────────────────────────────────────┐
│                  Flask API Gateway                      │
│  - Auth & Session Mgmt   - REST / WebSocket Endpoints   │
│  - Event Ingestion       - Report Exporter              │
└────────┬───────────────────────────┬───────────────────┘
         │                           │
         │                           │
         ▼                           ▼
┌─────────────────────┐      ┌────────────────────────┐
│ Vision Inference    │      │ Audio/Telemetry Engine │
│  (YOLOv8, dlib)     │      │  (VAD, anomaly)        │
└────────┬────────────┘      └────────┬───────────────┘
         │                             │
         └─────┬───────────────────────┘
               ▼
        ┌───────────────────────┐
        │ Risk Scoring Engine   │
        │  - Feature weights    │
        │  - Alert rules        │
        └─────────┬─────────────┘
                  ▼
        ┌───────────────────────┐
        │ Persistence Layer     │
        │  (SQLite/PostgreSQL)  │
        └───────────────────────┘
```

## 2. Sequence Diagram — Live Session Monitoring
```
Participant      Capture Client        Flask API        Vision Worker     Risk Engine     Dashboard
    |                  |                   |                 |                |              |
    |---Join Exam----->|                   |                 |                |              |
    |                  |---WebRTC Offer-->|                 |                |              |
    |                  |<--SRTP Streams---|                 |                |              |
    |                  |== Frames ==>     |---enqueue-----> |                |              |
    |                  |                  |                 |--detections--> |              |
    |                  |                  |                 |                |--risk push-> |
    |                  |                  |<--alert event---|                |<--poll------ |
```

## 3. Deployment Diagram
```
┌──────────────────────────────┐
│   Kubernetes / Docker Host   │
│ ┌───────────┐   ┌──────────┐ │
│ │ Flask API │   │ Frontend │ │  (Node 1 / CPU)
│ └────┬──────┘   └────┬─────┘ │
│      │               │       │
│ ┌────▼────────┐ ┌────▼─────┐ │
│ │ Vision Pod  │ │ Audio Pod│ │  (Node 2 / GPU optional)
│ └────┬────────┘ └────┬─────┘ │
│      │               │       │
│ ┌────▼──────────────────────┐│
│ │ PostgreSQL + Object Store ││  (Stateful set / managed DB)
│ └───────────────────────────┘│
└──────────────────────────────┘
```

## 4. Data Pipeline Diagram
```
Capture Streams --> Preprocessing --> YOLO/Gaze/VAD --> Feature Store --> Risk Scores --> Reports
         │               │               │                │                │              │
         │               └─Normalization─┘                │                │              │
         └─Metadata──────────────────────────────────────┘                │              │
                                                   └─Event Log────────────┘              │
                                                                       └─Dashboard/API───┘
```

## 5. Explanation
- **High-Level Diagram** highlights the interaction between client devices, the central API, inference services, and storage.
- **Sequence Diagram** depicts the runtime flow once a candidate joins: continuous streams feed detectors which trigger risk updates for proctors.
- **Deployment Diagram** clarifies how components map onto containerized infrastructure, emphasizing GPU-friendly inference pods.
- **Data Pipeline Diagram** shows the transformation from raw capture streams to risk reports, reinforcing auditability.

These visuals collectively demonstrate compliance-ready architecture for college submissions while leaving room for future scalability and research features.

