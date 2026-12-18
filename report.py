"""월별·증권사별 매매 보고서."""


def build_monthly_report(trades):
    """(월, 증권사)별 매매 요약을 반환한다.

      반환 형식: [{"month": "2025-03", "broker": "kiwoom",
                   "trade_count": 4, "buy_amount": 3020000,
                   "sell_amount": 1125000, "fees": 1560}, ...]
    """
    report = {}
    for trade in trades:
        key = (trade["date"][:7], trade["broker"])
        row = report.setdefault(key, {
            "month": key[0], "broker": key[1], "trade_count": 0,
            "buy_amount": 0, "sell_amount": 0, "fees": 0,
        })
        row["trade_count"] += 1
        row["fees"] += trade["fee"]
        amount = trade["qty"] * trade["price"]
        if trade["side"] == "BUY":
            row["buy_amount"] += amount
        else:
            row["sell_amount"] += amount

    return [report[key] for key in sorted(report)]
