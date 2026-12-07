"""Backtest a 60/40 ETF allocation against a benchmark.

Shows: the portfolio wiring from backtest_portfolio.py with two ETFs (SPY.US 0.6, AGG.US 0.4) rebalanced
quarterly, backtested with `Client.run_backtest`; then the benchmark's prices over the same dates read with
`Client.execute` (map_identifiers and i1_core_eod through POST /execute, which persists nothing and is not
a backtest). Prints total return and maximum drawdown for both.

Needs: INDEXONE_API_KEY. The run counts as one backtest against your plan.

    python examples/sixty_forty.py
"""

import indexone

from backtest_portfolio import portfolio_index

BENCHMARK = "SPY.US"


def max_drawdown(values):
    peak, worst = values[0], 0.0
    for v in values:
        peak = max(peak, v)
        worst = min(worst, v / peak - 1)
    return worst


if __name__ == "__main__":
    client = indexone.Client()
    result = client.run_backtest(portfolio_index(
        "60/40", [{"symbol": "SPY.US", "weight": 0.6}, {"symbol": "AGG.US", "weight": 0.4}]))
    start, end = result["start"]["time"][:10], result["end"]["time"][:10]

    prices = client.execute([
        {"id": "trigger", "operation": "manual_trigger", "parameters": {}},
        {"id": "benchmark", "operation": "map_identifiers", "parameters": {"data": [{"symbol": BENCHMARK}]},
         "input": [{"$ref": "trigger"}]},
        {"id": "eod", "operation": "i1_core_eod", "parameters": {
            "filters": [{"field": "id", "operator": "in", "value": {"$ref": "benchmark.output#id"}},
                        {"field": "date", "operator": "gte", "value": start},
                        {"field": "date", "operator": "lte", "value": end}],
            "attributes": ["date", "adjClose"]}, "input": [{"$ref": "benchmark"}]},
    ])["eod"]  # a table arrives column-wise: {"date": [...], "adjClose": [...]}
    closes = [close for _, close in sorted(zip(prices["date"], prices["adjClose"]))]

    portfolio = [point["value"] for point in result["values"]]
    print(f"{start} to {end}, total return")
    print(f"  60/40 (SPY.US 0.6 / AGG.US 0.4)  {result['cumulative_return']:+7.1%}  "
          f"max drawdown {max_drawdown(portfolio):6.1%}")
    print(f"  {BENCHMARK:<32} {closes[-1] / closes[0] - 1:+7.1%}  max drawdown {max_drawdown(closes):6.1%}")
