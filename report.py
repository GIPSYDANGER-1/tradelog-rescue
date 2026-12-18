"""월별·증권사별 매매 보고서."""


def build_monthly_report(trades):
    """(월, 증권사)별 매매 요약을 반환한다.

    각 항목은 월, 증권사, 거래 수, 매수·매도 금액, 수수료를 포함한다.
    """
    grouped = {}
    for trade in trades:
        month = trade["date"][:7]
        key = (month, trade["broker"])
        row = grouped.setdefault(key, {
            "month": month, "broker": trade["broker"], "trade_count": 0,
            "buy_amount": 0, "sell_amount": 0, "fees": 0,
        })
        row["trade_count"] += 1
        amount = trade["qty"] * trade["price"]
        if trade["side"] == "BUY":
            row["buy_amount"] += amount
        elif trade["side"] == "SELL":
            row["sell_amount"] += amount
        else:
            raise ValueError(f"Unknown trade side: {trade['side']}")
        row["fees"] += trade["fee"]

    return [grouped[key] for key in sorted(grouped)]
