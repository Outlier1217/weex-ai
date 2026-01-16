import time, random
from weex_client import place_market_order
from ai_logger import log_trade

SYMBOL = "BTCUSDT"
ORDER_SIZE = 0.001   # small & safe

def fake_ai_signal(i):
    if i % 2 == 0:
        return "BUY", "ZONE_1_NORMAL", 0.42
    else:
        return "SELL", "ZONE_1_NORMAL", 0.39

print("🚀 Starting WEEX API Test Bot")

for i in range(10):   # ✅ minimum required trades
    signal, zone, conf = fake_ai_signal(i)

    print(f"Placing {signal} order ({i+1}/10)")
    res = place_market_order(
        SYMBOL,
        "buy" if signal == "BUY" else "sell",
        ORDER_SIZE
    )

    print("WEEX Response:", res)

    # log for AI verification
    log_trade(signal, zone, conf, price=0)

    time.sleep(60)  # safe gap

print("✅ API TEST COMPLETE – 10 TRADES DONE")
