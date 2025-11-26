"""ML services for image analysis, OCR, sentiment, and market prediction."""
from __future__ import annotations

import io
from typing import Any

import numpy as np
import torch
from PIL import Image
from torchvision import models, transforms
from transformers import pipeline

try:
    import easyocr
except ImportError:
    easyocr = None

# Global model instances (lazy-loaded)
_image_model: Any = None
_sentiment_pipeline: Any = None
_ocr_reader: Any = None


def get_image_model():
    """Load ResNet50 for image feature extraction."""
    global _image_model
    if _image_model is None:
        model = models.resnet50(weights=models.ResNet50_Weights.IMAGENET1K_V2)
        model.eval()
        _image_model = model
    return _image_model


def get_sentiment_pipeline():
    """Load sentiment analysis pipeline."""
    global _sentiment_pipeline
    if _sentiment_pipeline is None:
        _sentiment_pipeline = pipeline(
            "sentiment-analysis",
            model="cardiffnlp/twitter-roberta-base-sentiment-latest",
            device=0 if torch.cuda.is_available() else -1,
        )
    return _sentiment_pipeline


def get_ocr_reader():
    """Initialize EasyOCR reader."""
    global _ocr_reader
    if _ocr_reader is None and easyocr is not None:
        _ocr_reader = easyocr.Reader(["en"], gpu=torch.cuda.is_available())
    return _ocr_reader


def extract_image_features(image_bytes: bytes) -> np.ndarray:
    """Extract features from image using ResNet50."""
    model = get_image_model()
    transform = transforms.Compose(
        [
            transforms.Resize(256),
            transforms.CenterCrop(224),
            transforms.ToTensor(),
            transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225]),
        ]
    )

    image = Image.open(io.BytesIO(image_bytes)).convert("RGB")
    image_tensor = transform(image).unsqueeze(0)

    with torch.no_grad():
        features = model(image_tensor)
        features_np = features.squeeze().cpu().numpy()

    return features_np


def extract_text_from_image(image_bytes: bytes) -> str:
    """Extract text from image using OCR."""
    reader = get_ocr_reader()
    if reader is None:
        return ""

    image = Image.open(io.BytesIO(image_bytes))
    image_np = np.array(image)

    results = reader.readtext(image_np)
    extracted_text = " ".join([result[1] for result in results])
    return extracted_text


def analyze_sentiment(text: str) -> dict[str, Any]:
    """Analyze text sentiment using RoBERTa."""
    if not text.strip():
        return {"label": "NEUTRAL", "score": 0.5}

    pipeline_obj = get_sentiment_pipeline()
    result = pipeline_obj(text)[0]

    label_map = {"LABEL_0": "NEGATIVE", "LABEL_1": "NEUTRAL", "LABEL_2": "POSITIVE"}
    label = label_map.get(result["label"], "NEUTRAL")

    return {"label": label, "score": result["score"]}


def infer_image_sentiment(image_features: np.ndarray) -> dict[str, Any]:
    """Infer sentiment from image features (simplified heuristic)."""
    feature_mean = np.mean(image_features)
    feature_std = np.std(image_features)

    if feature_mean > 0.1:
        sentiment = "POSITIVE"
        confidence = min(0.9, 0.5 + abs(feature_mean) * 0.5)
    elif feature_mean < -0.1:
        sentiment = "NEGATIVE"
        confidence = min(0.9, 0.5 + abs(feature_mean) * 0.5)
    else:
        sentiment = "NEUTRAL"
        confidence = 0.6

    return {"label": sentiment, "score": confidence}


def combine_sentiments(image_sent: dict, text_sent: dict) -> dict[str, Any]:
    """Combine image and text sentiments."""
    image_label = image_sent["label"]
    text_label = text_sent["label"]
    image_score = image_sent["score"]
    text_score = text_sent["score"]

    label_weights = {"POSITIVE": 1, "NEUTRAL": 0, "NEGATIVE": -1}
    combined_score = (label_weights[image_label] * image_score + label_weights[text_label] * text_score) / 2.0

    if combined_score > 0.2:
        final_label = "POSITIVE"
    elif combined_score < -0.2:
        final_label = "NEGATIVE"
    else:
        final_label = "NEUTRAL"

    return {
        "label": final_label,
        "score": abs(combined_score),
        "image_sentiment": image_label,
        "text_sentiment": text_label,
    }


def predict_price_change(sentiment_score: float, current_price: float, horizon_hours: int = 24) -> dict[str, Any]:
    """Simple LSTM-inspired prediction (simplified for demo)."""
    volatility_factor = 0.02
    sentiment_impact = sentiment_score * volatility_factor * (horizon_hours / 24.0)

    predicted_price = current_price * (1 + sentiment_impact)
    price_change_percent = sentiment_impact * 100

    confidence = min(0.95, 0.6 + abs(sentiment_score) * 0.3)

    return {
        "predicted_price": round(predicted_price, 2),
        "price_change_percent": round(price_change_percent, 2),
        "confidence": round(confidence, 2),
    }

