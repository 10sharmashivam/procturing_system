# Architecture Diagrams

## System Architecture Overview

```
┌─────────────────────────────────────────────────────────────────┐
│                         Frontend Layer                           │
│  ┌──────────────────────────────────────────────────────────┐   │
│  │  Next.js Dashboard (TypeScript/React)                    │   │
│  │  - Image Upload Component                                 │   │
│  │  - Dashboard Statistics                                   │   │
│  │  - Recent Analyses Display                                 │   │
│  │  - Real-time Data Refresh                                 │   │
│  └──────────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────────┘
                              │
                              │ HTTP/REST API
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                      Backend API Layer                           │
│  ┌──────────────────────────────────────────────────────────┐   │
│  │  Flask REST API (Python)                                 │   │
│  │  - /api/analyze (POST) - Image analysis                  │   │
│  │  - /api/assets (GET) - Asset listing                     │   │
│  │  - /api/dashboard (GET) - Statistics                      │   │
│  │  - /api/predict (POST) - Price prediction                │   │
│  └──────────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────────┘
                              │
                              │
        ┌─────────────────────┴─────────────────────┐
        │                                             │
        ▼                                             ▼
┌──────────────────┐                    ┌──────────────────┐
│  ML Services     │                    │  Database Layer   │
│  Pipeline        │                    │  (SQLite)         │
└──────────────────┘                    └──────────────────┘
```

## Multi-Modal Analysis Pipeline

```
                    ┌─────────────┐
                    │ Image Input │
                    │  (Upload)   │
                    └──────┬──────┘
                           │
        ┌──────────────────┴──────────────────┐
        │                                       │
        ▼                                       ▼
┌──────────────┐                      ┌──────────────┐
│  ResNet50    │                      │   EasyOCR    │
│  (PyTorch)   │                      │   (OCR)      │
│              │                      │              │
│ Extract      │                      │ Extract      │
│ Image        │                      │ Text         │
│ Features     │                      │ Overlays     │
└──────┬───────┘                      └──────┬───────┘
       │                                      │
       │                                      ▼
       │                            ┌──────────────┐
       │                            │   RoBERTa    │
       │                            │ (Transformers│
       │                            │   Hugging    │
       │                            │    Face)     │
       │                            │              │
       │                            │ Text         │
       │                            │ Sentiment    │
       │                            └──────┬───────┘
       │                                   │
       └───────────┬──────────────────────┘
                   │
                   ▼
          ┌─────────────────┐
          │  Fusion Module  │
          │                 │
          │ Combine Image   │
          │ + Text          │
          │ Sentiment       │
          └────────┬────────┘
                   │
                   ▼
          ┌─────────────────┐
          │  Prediction     │
          │  Engine         │
          │                 │
          │ LSTM-inspired   │
          │ Price Forecast  │
          └────────┬────────┘
                   │
                   ▼
          ┌─────────────────┐
          │  SQLite DB      │
          │  Storage        │
          └─────────────────┘
```

## Component Interaction Sequence

```
User          Frontend        Flask API      ML Services      Database
 │               │                │               │               │
 │──Upload Image─>│               │               │               │
 │               │──POST /analyze─>│              │               │
 │               │                │──extract───>│               │
 │               │                │  features    │               │
 │               │                │              │               │
 │               │                │<─image──────│               │
 │               │                │  features    │               │
 │               │                │              │               │
 │               │                │──OCR───────>│               │
 │               │                │  extract     │               │
 │               │                │              │               │
 │               │                │<─text───────│               │
 │               │                │              │               │
 │               │                │──sentiment──>│               │
 │               │                │  analyze     │               │
 │               │                │              │               │
 │               │                │<─sentiment───│               │
 │               │                │  score       │               │
 │               │                │              │               │
 │               │                │──fuse───────>│               │
 │               │                │  combine     │               │
 │               │                │              │               │
 │               │                │<─combined────│               │
 │               │                │  sentiment   │               │
 │               │                │              │               │
 │               │                │──save───────>│               │
 │               │                │              │               │
 │               │                │              │──INSERT──────>│
 │               │                │              │               │
 │               │                │              │<─success─────│
 │               │                │<─analysis────│               │
 │               │                │  result      │               │
 │               │<─JSON Response─│              │               │
 │<─Display───────│                │              │               │
 │  Result        │                │              │               │
```

## Data Flow Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    External Data Sources                     │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐      │
│  │   Twitter    │  │    Reddit    │  │  News Sites   │      │
│  │    API       │  │     API     │  │   (Scraping) │      │
│  └──────┬───────┘  └──────┬───────┘  └──────┬───────┘      │
│         │                 │                  │               │
│         └─────────────────┴──────────────────┘               │
│                            │                                   │
│                            ▼                                   │
│                   ┌─────────────────┐                         │
│                   │  Image/Video    │                         │
│                   │  Content        │                         │
│                   └────────┬────────┘                         │
└────────────────────────────┼──────────────────────────────────┘
                             │
                             ▼
                    ┌─────────────────┐
                    │  Processing     │
                    │  Pipeline       │
                    └────────┬────────┘
                             │
        ┌─────────────────────┼─────────────────────┐
        │                     │                     │
        ▼                     ▼                     ▼
┌──────────────┐    ┌──────────────┐    ┌──────────────┐
│  ResNet50    │    │   EasyOCR    │    │   RoBERTa    │
│  Features    │    │   Text       │    │  Sentiment   │
└──────┬───────┘    └──────┬───────┘    └──────┬───────┘
       │                   │                   │
       └───────────────────┴───────────────────┘
                           │
                           ▼
                  ┌─────────────────┐
                  │  Fusion &       │
                  │  Prediction     │
                  └────────┬────────┘
                           │
                           ▼
                  ┌─────────────────┐
                  │  SQLite DB      │
                  │  - Assets       │
                  │  - Analyses     │
                  │  - Predictions  │
                  └────────┬────────┘
                           │
                           ▼
                  ┌─────────────────┐
                  │  Dashboard      │
                  │  Visualization  │
                  └─────────────────┘
```

## Technology Stack Diagram

```
┌─────────────────────────────────────────────────────────────┐
│                    Application Layer                         │
│                                                              │
│  ┌──────────────────────┐    ┌──────────────────────┐      │
│  │   Next.js Frontend   │    │   Flask Backend      │      │
│  │   - React/TS         │◄──►│   - Python           │      │
│  │   - Recharts         │    │   - REST API         │      │
│  └──────────────────────┘    └──────────────────────┘      │
│                                                              │
┌─────────────────────────────────────────────────────────────┐
│                    ML/AI Framework Layer                     │
│                                                              │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐      │
│  │   PyTorch    │  │ Transformers │  │   EasyOCR    │      │
│  │              │  │  (Hugging    │  │              │      │
│  │  ResNet50    │  │    Face)     │  │  OCR Engine  │      │
│  │  CNN Model   │  │  RoBERTa     │  │              │      │
│  └──────────────┘  └──────────────┘  └──────────────┘      │
│                                                              │
┌─────────────────────────────────────────────────────────────┐
│                    Data & Storage Layer                      │
│                                                              │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐      │
│  │   SQLite     │  │   NumPy      │  │   Pandas     │      │
│  │   Database   │  │   Arrays     │  │   DataFrames │      │
│  └──────────────┘  └──────────────┘  └──────────────┘      │
│                                                              │
┌─────────────────────────────────────────────────────────────┐
│                    Infrastructure Layer                      │
│                                                              │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐      │
│  │   Python     │  │   Node.js    │  │   HTTP/      │      │
│  │   3.10+      │  │   18+       │  │   REST       │      │
│  └──────────────┘  └──────────────┘  └──────────────┘      │
└─────────────────────────────────────────────────────────────┘
```

## Model Architecture Details

### ResNet50 Feature Extraction
```
Input Image (224x224x3)
    │
    ▼
┌─────────────────┐
│  Conv Block     │  (7x7, 64 filters)
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Max Pool       │  (3x3, stride 2)
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  ResNet Blocks  │  (4 stages, 2048 features)
│  - Bottleneck   │
│  - Skip Conns   │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Global Avg     │
│  Pooling        │
└────────┬────────┘
         │
         ▼
    [2048 features]
```

### RoBERTa Sentiment Pipeline
```
Extracted Text
    │
    ▼
┌─────────────────┐
│  Tokenization   │  (BPE, 50k vocab)
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  RoBERTa Base   │  (12 layers, 768 dim)
│  Transformer    │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Classification │  (3 classes)
│  Head           │  (POS/NEG/NEU)
└────────┬────────┘
         │
         ▼
    Sentiment Score
    + Confidence
```

## Deployment Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    Production Environment                     │
│                                                              │
│  ┌────────────────────────────────────────────────────┐    │
│  │              Load Balancer                          │    │
│  └──────────────────┬─────────────────────────────────┘    │
│                     │                                        │
│         ┌───────────┴───────────┐                          │
│         │                        │                          │
│         ▼                        ▼                          │
│  ┌──────────────┐      ┌──────────────┐                    │
│  │  Frontend    │      │  Backend     │                    │
│  │  (Next.js)   │      │  (Flask)     │                    │
│  │              │      │              │                    │
│  │  Static      │      │  API Server  │                    │
│  │  Hosting     │      │  + ML Models│                    │
│  └──────────────┘      └──────┬───────┘                    │
│                               │                             │
│                               ▼                             │
│                      ┌──────────────┐                       │
│                      │  Database    │                       │
│                      │  (PostgreSQL │                       │
│                      │   / SQLite)  │                       │
│                      └──────────────┘                       │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

## Notes

- **ResNet50**: Pre-trained on ImageNet, used for visual feature extraction
- **RoBERTa**: Fine-tuned on Twitter data for financial sentiment
- **EasyOCR**: Supports 80+ languages, GPU-accelerated
- **Fusion Strategy**: Weighted combination of image and text sentiment scores
- **Prediction Model**: Simplified LSTM-inspired architecture (can be extended to full LSTM/Transformer)


