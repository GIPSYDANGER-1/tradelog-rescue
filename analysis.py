"""종목별 실현손익을 계산한다 (이동평균법)."""


def summarize_by_symbol(trades):
    book = {}
    for t in sorted(trades, key=lambda x: x["date"]):
        s = book.setdefault(t["symbol"], {
            "symbol": t["symbol"], "name": t["name"],
            "cost_basis": 0.0, "holding_qty": 0,
            "realized_pnl": 0.0, "fees": 0.0,
        })
        s["fees"] += t["fee"]
        if t["side"] == "BUY":
            s["cost_basis"] += t["price"] * t["qty"]
            s["holding_qty"] += t["qty"]
        else:
            avg_cost = s["cost_basis"] / s["holding_qty"]
            s["realized_pnl"] += (t["price"] - avg_cost) * t["qty"]
            s["cost_basis"] -= avg_cost * t["qty"]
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
