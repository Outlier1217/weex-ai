# weex_client.py
import time, hmac, hashlib, base64, requests, json, os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("WEEX_API_KEY")
SECRET = os.getenv("WEEX_SECRET_KEY")
PASSPHRASE = os.getenv("WEEX_PASSPHRASE")
BASE_URL = os.getenv("WEEX_BASE_URL")

def sign(timestamp, method, path, body=""):
    msg = f"{timestamp}{method}{path}{body}"
    hmac_key = base64.b64decode(SECRET)
    signature = hmac.new(hmac_key, msg.encode(), hashlib.sha256)
    return base64.b64encode(signature.digest()).decode()

def headers(method, path, body=""):
    ts = str(int(time.time() * 1000))
    return {
        "WEEX-API-KEY": API_KEY,
        "WEEX-API-SIGN": sign(ts, method, path, body),
        "WEEX-API-TIMESTAMP": ts,
        "WEEX-API-PASSPHRASE": PASSPHRASE,
        "Content-Type": "application/json"
    }

def place_market_order(symbol, side, size):
    path = "/api/v2/order/place"
    body = json.dumps({
        "symbol": symbol,
        "side": side,
        "type": "market",
        "size": size
    })

    r = requests.post(
        BASE_URL + path,
        headers=headers("POST", path, body),
        data=body,
        timeout=10
    )

    print("STATUS CODE:", r.status_code)
    print("RAW RESPONSE:", r.text)

    try:
        return r.json()
    except Exception:
        return {
            "error": "Non-JSON response",
            "status_code": r.status_code,
            "raw": r.text
        }
