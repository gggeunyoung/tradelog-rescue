"""종목별 실현손익을 계산한다 (이동평균법)."""


def summarize_by_symbol(trades):
    book = {}
    for t in sorted(trades, key=lambda x: x["date"]):
        s = book.setdefault(t["symbol"], {
            "symbol": t["symbol"], "name": t["name"],
            "avg_cost": 0.0, "holding_qty": 0,
            "realized_pnl": 0.0, "fees": 0.0,
        })
        s["fees"] += t["fee"]
        if t["side"] == "BUY":
            total_cost = s["avg_cost"] * s["holding_qty"]
            s["holding_qty"] += t["qty"]
            s["avg_cost"] = (total_cost + t["price"] * t["qty"]) / s["holding_qty"]
        else:
            s["realized_pnl"] += (t["price"] - s["avg_cost"]) * t["qty"]
            s["holding_qty"] -= t["qty"]

    result = []
    for s in sorted(book.values(), key=lambda x: x["symbol"]):
        result.append({
            "symbol": s["symbol"], "name": s["name"],
            "holding_qty": s["holding_qty"],
            "realized_pnl": round(s["realized_pnl"], 2),
            "fees": round(s["fees"], 2),
        })
    return result
