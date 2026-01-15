Multi-Timeframe Zone-Aware GRU Model for Crypto Market Regime Detection
🔹 Project Overview

This project presents a multi-timeframe, zone-aware GRU (Gated Recurrent Unit) model designed for short-term crypto market prediction and regime detection.

Instead of relying on a single historical window or blindly generating buy/sell signals, the model is structured to adapt its behavior based on how far the current market price deviates from historical price zones, thereby avoiding common overbought and oversold traps.

The system is built specifically with robustness, interpretability, and controlled risk behavior in mind, making it suitable for real-time algorithmic trading environments and AI trading competitions.

🔹 Data Collection

Asset: Bitcoin (BTC-USD)

Source: Yahoo Finance

Timeframe: 5-minute candles

Historical Range: Last 60 days

Total Candles: ~16,700+

This timeframe provides sufficient granularity for short-term signal generation while preserving enough historical depth for regime awareness.

🔹 Feature Engineering

Each candle is enriched with multiple price-based, momentum-based, and volatility-based indicators to give the model a holistic view of market conditions.

📊 Engineered Features (12 total)

Close Price

Volume

RSI (14)

Volatility (High–Low / Close)

SMA 20

SMA 50

MACD

MACD Signal

Bollinger Band Upper

Bollinger Band Lower

VWAP

ATR (14)

All features are scaled using MinMaxScaler to ensure stable neural network training.

🔹 Core Idea: Zone-Based Market Awareness

A major challenge with traditional ML trading models is that they often fail when price moves outside the recent historical range, producing confident but incorrect predictions during extreme market conditions.

To solve this, the model introduces a three-zone architecture.

🔹 Multi-Zone Candle Segmentation Strategy

Instead of using a single lookback window, historical data is divided into three progressive zones:

Zone	Candles Used	Purpose
Zone 1	Last 400 candles	Normal market behavior
Zone 2	Last 600 candles	Overbought / oversold protection
Zone 3	Last 800 candles	Extreme market regime detection
🧠 Strategy Logic

Zone 1 (400 candles)

The model connects the live price with the most recent 400 candles.

Used for normal market conditions where price is within recent structure.

Allows confident directional predictions.

Zone 2 (600 candles)

Activated when price breaks beyond the recent 400-candle range.

Helps the model avoid false signals caused by short-term extremes.

Reduces overbought / oversold bias.

Zone 3 (800 candles)

Used when price moves beyond both short-term and mid-term historical zones.

Indicates an extreme or abnormal market condition.

In this zone, the system prefers to:

Wait for price to return to a valid zone, or

Retrain / recalibrate the model with new data

This design ensures the model does not force predictions in unstable market regimes.

🔹 Model Architecture

The architecture is a multi-input GRU network, where each zone is processed independently before being merged.

🏗 Architecture Summary

Input Branch 1:
GRU stack for last 400 candles

Input Branch 2:
GRU stack for last 600 candles

Input Branch 3:
GRU stack for last 800 candles

Each branch consists of:

GRU (128 units, sequence output)

Batch Normalization

GRU (64 units)

Dropout (regularization)

The outputs of all three branches are:

Concatenated

Passed through dense layers with batch normalization and dropout

Final output layer uses sigmoid activation

This structure allows the model to learn short-term momentum, mid-term correction risk, and long-term regime context simultaneously.

🔹 Prediction Target

The model predicts the directional bias of the next 15-minute window, based on the average price movement of the next few candles.

Rather than acting as a direct trading engine, the output is designed to be:

Interpretable

Confidence-based

Compatible with rule-based execution systems

🔹 Training Setup

Loss Function: Binary Cross-Entropy

Optimizer: Adam

Metrics: Accuracy, MSE

Callbacks:

Early Stopping (restore best weights)

Reduce Learning Rate on Plateau

📊 Dataset Split

Training: 70%

Validation: 15%

Test: 15%

✅ Final Test Performance

Test Accuracy: ~82%

Test Loss: ~0.43

(Results shown only to validate learning stability, not for profit claims.)

🔹 Risk & Design Philosophy

The AI model focuses only on market understanding and prediction.

Risk management, position sizing, and execution logic are intentionally kept outside the neural network.

This separation ensures:

Transparency

Stability

Compliance with competition rules

Easier auditing and improvement

🔹 Why This Architecture Fits WEEX AI Hackathon

Multi-timeframe intelligence

Explicit protection against overbought / oversold traps

No high-leverage or gambling logic

Explainable, modular, and extensible design

Ready for controlled API-based live testing

🔹 Next Phase (After API Approval)

Upon receiving WEEX API access:

The same model will be connected to live market feeds

Predictions will be executed under competition constraints

AI logs and performance metrics will be generated transparently

🔹 Disclaimer

This project is built for research, experimentation, and competition purposes only.
It is not financial advice and makes no profit guarantees.

✅ Status

✔ Architecture ready
✔ Model trained and validated
✔ Zone-based strategy implemented
✔ Prepared for WEEX API integration

🚀 Author

Mustak Aalam
AI Trading Strategy | Multi-Timeframe Market Modeling