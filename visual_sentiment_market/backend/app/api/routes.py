"""API routes for market sentiment analysis."""
from __future__ import annotations

from flask import Blueprint, abort, jsonify, request
from sqlalchemy import select

from ..db import get_session
from ..models.entities import Asset, SentimentAnalysis, MarketPrediction
from ..services.ml_services import (
    analyze_sentiment,
    combine_sentiments,
    extract_image_features,
    extract_text_from_image,
    infer_image_sentiment,
    predict_price_change,
)

api_bp = Blueprint("api", __name__)


@api_bp.post("/analyze")
def analyze_image():
    """Analyze image for sentiment and extract text."""
    if "image" not in request.files:
        return jsonify({"error": "No image file provided"}), 400

    image_file = request.files["image"]
    asset_symbol = request.form.get("symbol", "UNKNOWN")
    source_url = request.form.get("source_url", "")

    image_bytes = image_file.read()

    # Extract features and text
    image_features = extract_image_features(image_bytes)
    extracted_text = extract_text_from_image(image_bytes)

    # Analyze sentiments
    image_sent = infer_image_sentiment(image_features)
    text_sent = analyze_sentiment(extracted_text) if extracted_text else {"label": "NEUTRAL", "score": 0.5}
    combined = combine_sentiments(image_sent, text_sent)

    # Get or create asset
    session = get_session()
    try:
        asset = session.scalar(select(Asset).where(Asset.symbol == asset_symbol))
        if not asset:
            asset = Asset(symbol=asset_symbol, name=asset_symbol, asset_type="stock")
            session.add(asset)
            session.commit()

        # Save analysis
        analysis = SentimentAnalysis(
            asset_id=asset.id,
            source_url=source_url,
            extracted_text=extracted_text,
            image_sentiment=image_sent["label"].lower(),
            text_sentiment=text_sent["label"].lower(),
            combined_sentiment=combined["label"].lower(),
            confidence=combined["score"],
        )
        session.add(analysis)
        session.commit()

        return jsonify(
            {
                "analysis_id": analysis.id,
                "extracted_text": extracted_text,
                "image_sentiment": image_sent["label"],
                "text_sentiment": text_sent["label"],
                "combined_sentiment": combined["label"],
                "confidence": combined["score"],
            }
        )
    finally:
        session.close()


@api_bp.get("/assets")
def list_assets():
    """List all tracked assets."""
    session = get_session()
    try:
        assets = session.scalars(select(Asset)).all()
        return jsonify(
            {
                "assets": [
                    {
                        "id": a.id,
                        "symbol": a.symbol,
                        "name": a.name,
                        "asset_type": a.asset_type,
                    }
                    for a in assets
                ]
            }
        )
    finally:
        session.close()


@api_bp.get("/assets/<int:asset_id>/analyses")
def get_asset_analyses(asset_id: int):
    """Get sentiment analyses for an asset."""
    session = get_session()
    try:
        asset = session.get(Asset, asset_id)
        if not asset:
            abort(404, description="Asset not found")

        analyses = (
            session.scalars(
                select(SentimentAnalysis)
                .where(SentimentAnalysis.asset_id == asset_id)
                .order_by(SentimentAnalysis.created_at.desc())
            ).all()
        )

        return jsonify(
            {
                "asset": {"id": asset.id, "symbol": asset.symbol, "name": asset.name},
                "analyses": [
                    {
                        "id": a.id,
                        "source_url": a.source_url,
                        "extracted_text": a.extracted_text,
                        "combined_sentiment": a.combined_sentiment,
                        "confidence": a.confidence,
                        "created_at": a.created_at.isoformat(),
                    }
                    for a in analyses
                ],
            }
        )
    finally:
        session.close()


@api_bp.get("/assets/<int:asset_id>/predictions")
def get_asset_predictions(asset_id: int):
    """Get market predictions for an asset."""
    session = get_session()
    try:
        asset = session.get(Asset, asset_id)
        if not asset:
            abort(404, description="Asset not found")

        predictions = (
            session.scalars(
                select(MarketPrediction)
                .where(MarketPrediction.asset_id == asset_id)
                .order_by(MarketPrediction.created_at.desc())
            ).all()
        )

        return jsonify(
            {
                "asset": {"id": asset.id, "symbol": asset.symbol, "name": asset.name},
                "predictions": [
                    {
                        "id": p.id,
                        "current_price": p.current_price,
                        "predicted_price": p.predicted_price,
                        "price_change_percent": p.price_change_percent,
                        "sentiment_score": p.sentiment_score,
                        "confidence": p.confidence,
                        "created_at": p.created_at.isoformat(),
                    }
                    for p in predictions
                ],
            }
        )
    finally:
        session.close()


@api_bp.post("/predict")
def create_prediction():
    """Create a market prediction based on sentiment."""
    data = request.json or {}
    asset_id = data.get("asset_id")
    current_price = data.get("current_price")
    sentiment_score = data.get("sentiment_score", 0.0)
    horizon_hours = data.get("horizon_hours", 24)

    if not asset_id or not current_price:
        return jsonify({"error": "asset_id and current_price required"}), 400

    session = get_session()
    try:
        asset = session.get(Asset, asset_id)
        if not asset:
            abort(404, description="Asset not found")

        prediction_data = predict_price_change(sentiment_score, current_price, horizon_hours)

        prediction = MarketPrediction(
            asset_id=asset_id,
            current_price=current_price,
            predicted_price=prediction_data["predicted_price"],
            price_change_percent=prediction_data["price_change_percent"],
            sentiment_score=sentiment_score,
            prediction_horizon=horizon_hours,
            confidence=prediction_data["confidence"],
        )
        session.add(prediction)
        session.commit()

        return jsonify(
            {
                "prediction_id": prediction.id,
                "current_price": prediction.current_price,
                "predicted_price": prediction.predicted_price,
                "price_change_percent": prediction.price_change_percent,
                "confidence": prediction.confidence,
            }
        )
    finally:
        session.close()


@api_bp.get("/dashboard")
def get_dashboard_stats():
    """Get dashboard statistics."""
    session = get_session()
    try:
        total_assets = session.scalar(select(Asset).count()) or 0
        total_analyses = session.scalar(select(SentimentAnalysis).count()) or 0
        total_predictions = session.scalar(select(MarketPrediction).count()) or 0

        recent_analyses = (
            session.scalars(
                select(SentimentAnalysis).order_by(SentimentAnalysis.created_at.desc()).limit(5)
            ).all()
        )

        return jsonify(
            {
                "stats": {
                    "total_assets": total_assets,
                    "total_analyses": total_analyses,
                    "total_predictions": total_predictions,
                },
                "recent_analyses": [
                    {
                        "id": a.id,
                        "asset_symbol": a.asset.symbol,
                        "sentiment": a.combined_sentiment,
                        "confidence": a.confidence,
                        "created_at": a.created_at.isoformat(),
                    }
                    for a in recent_analyses
                ],
            }
        )
    finally:
        session.close()

