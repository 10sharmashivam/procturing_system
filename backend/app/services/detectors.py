"""Reusable computer-vision helpers powered by open-source YOLOv8 models."""
from __future__ import annotations

import io
from dataclasses import dataclass
from typing import List, Sequence

import cv2  # type: ignore
import numpy as np
from ultralytics import YOLO


TARGET_CLASSES = {"person", "cell phone", "laptop", "book"}


@dataclass
class Detection:
    label: str
    confidence: float
    bbox: Sequence[float]


class VisionDetector:
    """Lightweight wrapper around the pretrained YOLOv8n model."""

    _model: YOLO | None = None

    def __init__(self, weights: str = "yolov8n.pt") -> None:
        if VisionDetector._model is None:
            VisionDetector._model = YOLO(weights)
        self.model = VisionDetector._model

    def predict(self, frame_bytes: bytes) -> List[Detection]:
        image = cv2.imdecode(np.frombuffer(frame_bytes, np.uint8), cv2.IMREAD_COLOR)
        if image is None:
            raise ValueError("Unable to decode image bytes")

        results = self.model.predict(source=image, verbose=False)
        detections: List[Detection] = []
        for result in results:
            for box in result.boxes:
                cls_id = int(box.cls.item())
                label = result.names.get(cls_id, str(cls_id))
                if label not in TARGET_CLASSES:
                    continue
                bbox = box.xyxy[0].tolist()
                detections.append(
                    Detection(
                        label=label,
                        confidence=float(box.conf.item()),
                        bbox=bbox,
                    )
                )
        return detections


# Singleton detector used by the API.
vision_detector = VisionDetector()

