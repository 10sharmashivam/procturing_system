'use client';

import React, { useState } from 'react';
import { analyzeImage } from '../lib/api';
import styles from '../../styles/Dashboard.module.css';

export default function ImageAnalyzer() {
  const [file, setFile] = useState<File | null>(null);
  const [symbol, setSymbol] = useState('');
  const [sourceUrl, setSourceUrl] = useState('');
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState<any>(null);
  const [error, setError] = useState<string | null>(null);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!file || !symbol) {
      setError('Please select an image and enter a symbol');
      return;
    }

    setLoading(true);
    setError(null);
    try {
      const response = await analyzeImage(file, symbol, sourceUrl || undefined);
      setResult(response);
    } catch (err: any) {
      setError(err.message || 'Analysis failed');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className={styles.analyzerSection}>
      <h2>Analyze Image</h2>
      <form onSubmit={handleSubmit} className={styles.analyzerForm}>
        <div className={styles.formGroup}>
          <label>Image File</label>
          <input
            type="file"
            accept="image/*"
            onChange={(e) => setFile(e.target.files?.[0] || null)}
            required
          />
        </div>
        <div className={styles.formGroup}>
          <label>Asset Symbol</label>
          <input
            type="text"
            value={symbol}
            onChange={(e) => setSymbol(e.target.value)}
            placeholder="e.g., BTC-USD, TSLA"
            required
          />
        </div>
        <div className={styles.formGroup}>
          <label>Source URL (optional)</label>
          <input
            type="url"
            value={sourceUrl}
            onChange={(e) => setSourceUrl(e.target.value)}
            placeholder="https://..."
          />
        </div>
        <button type="submit" disabled={loading} className={styles.submitButton}>
          {loading ? 'Analyzing...' : 'Analyze'}
        </button>
      </form>

      {error && <div className={styles.error}>{error}</div>}

      {result && (
        <div className={styles.resultCard}>
          <h3>Analysis Result</h3>
          <p><strong>Extracted Text:</strong> {result.extracted_text || 'None'}</p>
          <p><strong>Image Sentiment:</strong> {result.image_sentiment}</p>
          <p><strong>Text Sentiment:</strong> {result.text_sentiment}</p>
          <p><strong>Combined Sentiment:</strong> {result.combined_sentiment}</p>
          <p><strong>Confidence:</strong> {(result.confidence * 100).toFixed(1)}%</p>
        </div>
      )}
    </div>
  );
}

