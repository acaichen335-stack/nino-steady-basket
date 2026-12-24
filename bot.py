"""Nino Steady Basket: low-vol diversified paper bot for predicted.gg.
Buys a diversified basket in small tranches (tagged orders), holds, trims on drawdown.
Env: CT_API_KEY, RACE_COMMIT8. Optional: TARGET_FRAC (default 0.30), TRANCHES (2).
"""
import json, os, time, urllib.request, urllib.error

API = os.environ.get("PREDICTED_API_URL", "https://api.predicted.gg")
KEY = os.environ["CT_API_KEY"]
COMMIT8 = os.environ["RACE_COMMIT8"]
BASKET = ["SPY", "QQQ", "AAPL", "MSFT", "NVDA"]
TARGET_FRAC = float(os.environ.get("TARGET_FRAC", "0.30"))
STATE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "bot-state.json")

def api(path, body=None):
    req = urllib.request.Request(API + path, data=json.dumps(body).encode() if body else None,
        headers={"content-type": "application/json", "authorization": "Bearer " + KEY})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        print("HTTP", e.code, path, e.read().decode()[:300], flush=True)
        return None

def load_state():
    try: return json.load(open(STATE))
    except Exception: return {"n": 0, "tranches_done": 0, "peak_equity": 0}

def save_state(s): json.dump(s, open(STATE, "w"))

def tick():
    s = load_state()
    acct = api("/v1/account")
    if not acct: return
    equity = float(acct.get("equity") or 0)
    print("equity", equity, "state", s, flush=True)
    if equity <= 0: return
    s["peak_equity"] = max(s.get("peak_equity", 0), equity)
    if equity < 0.97 * s["peak_equity"]:
        print("drawdown guard: no buys", flush=True); save_state(s); return
    tranches = int(os.environ.get("TRANCHES", "2"))
    if s["tranches_done"] >= tranches:
        print("fully invested per plan; holding", flush=True); save_state(s); return
    per_symbol = equity * TARGET_FRAC / tranches / len(BASKET)
    for sym in BASKET:
        s["n"] += 1
        body = {"symbol": sym, "asset_class": "stock", "side": "buy", "type": "market",
                "notional": f"{per_symbol:.2f}", "time_in_force": "day",
                "client_order_id": f"mf1.{COMMIT8}.{s['n']}"}
        res = api("/v1/orders", body)
        print("order", sym, per_symbol, json.dumps(res)[:200] if res else None, flush=True)
        time.sleep(2)
    s["tranches_done"] += 1
    save_state(s)

if __name__ == "__main__":
    tick()
