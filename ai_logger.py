# ai_logger.py
import json, datetime

def log_trade(signal, zone, confidence, price):
    entry = {
        "timestamp": datetime.datetime.utcnow().isoformat(),
        "signal": signal,
        "zone": zone,
        "confidence": round(confidence, 4),
        "price": price
    }
    with open("ai_logs.jsonl", "a") as f:
        f.write(json.dumps(entry) + "\n")
