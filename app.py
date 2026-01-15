import os
import numpy as np
import psycopg2
import requests
from flask import Flask, render_template, redirect
from dotenv import load_dotenv
from tensorflow.keras.models import load_model

# ======================
# ENV + APP
# ======================
load_dotenv()
app = Flask(__name__)

# ======================
# DATABASE
# ======================
conn = psycopg2.connect(
    dbname=os.getenv("DB_NAME"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    port=os.getenv("DB_PORT")
)
cur = conn.cursor()

# ======================
# LOAD MODEL
# ======================
model = load_model("model/gru_trading_model.keras")

# ======================
# LIVE BTC PRICE
# ======================
def get_live_btc_price():
    try:
        r = requests.get(
            "https://api.coingecko.com/api/v3/simple/price",
            params={"ids": "bitcoin", "vs_currencies": "usd"},
            timeout=5
        )
        return float(r.json()["bitcoin"]["usd"])
    except:
        return None

# ======================
# MODEL INPUTS (DUMMY – shape correct)
# ======================
def get_model_inputs():
    return [
        np.random.rand(1, 400, 12),
        np.random.rand(1, 600, 12),
        np.random.rand(1, 800, 12)
    ]

# ======================
# ZONE + SIGNAL LOGIC
# ======================
def ai_decision():
    Xs, Xm, Xl = get_model_inputs()
    score = float(model.predict([Xs, Xm, Xl], verbose=0)[0][0])

    if abs(score) < 0.15:
        zone = "ZONE_1_NORMAL"
        signal = "BUY" if score > 0 else "SELL"
    elif abs(score) < 0.30:
        zone = "ZONE_2_PROTECTION"
        signal = "REDUCE_RISK"
    else:
        zone = "ZONE_3_EXTREME"
        signal = "WAIT"

    confidence = round(min(abs(score) * 100, 100), 2)

    return signal, zone, confidence, score

# ======================
# EXECUTE BACKTEST TRADE
# ======================
def run_ai_trade():
    price = get_live_btc_price()
    if price is None:
        return

    signal, zone, confidence, raw_score = ai_decision()

    entry = sl = tp = None
    action = signal

    atr = 100

    if signal == "BUY":
        entry = price
        sl = price - atr
        tp = price + atr * 1.5

    elif signal == "SELL":
        entry = price
        sl = price + atr
        tp = price - atr * 1.5

    # DB INSERT (ALL PYTHON TYPES)
    cur.execute("""
        INSERT INTO trades
        (action, entry, stop_loss, take_profit, confidence, llm_response)
        VALUES (%s,%s,%s,%s,%s,%s)
    """, (
        action,
        float(entry) if entry else None,
        float(sl) if sl else None,
        float(tp) if tp else None,
        float(confidence),
        f"{zone} | score={raw_score:.2f}"
    ))

    conn.commit()

# ======================
# ROUTES
# ======================
@app.route("/")
def index():
    cur.execute("""
        SELECT action, entry, stop_loss, take_profit,
               confidence, timestamp, llm_response
        FROM trades
        ORDER BY timestamp DESC
        LIMIT 20
    """)
    trades = cur.fetchall()

    return render_template(
        "index.html",
        trades=trades,
        price=get_live_btc_price()
    )

@app.route("/generate", methods=["POST"])
def generate():
    run_ai_trade()
    return redirect("/")

# ======================
if __name__ == "__main__":
    app.run(debug=True)
