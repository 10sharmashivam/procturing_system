# Architecture Draft

1. **Capture Layer**: Browser/WebRTC streams video, audio, and system events.
2. **Inference Layer**: Python services host vision (YOLOv8), gaze (dlib/mediapipe), and audio (VAD/anomaly) models.
3. **Scoring Engine**: Aggregates detections into per-event risk features and cumulative scores.
4. **Reporting & Dashboard**: Next.js dashboard for real-time monitoring and post-exam summaries.
5. **Storage**: SQLite for prototype, consider Postgres + blob storage later.
