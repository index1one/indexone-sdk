"""Backtest a personal portfolio of tickers and weights.

Shows: the platform's `personal_portfolio` example wiring (tickers and weights typed inline, rebalanced back
to those weights every quarter), backtested with `Client.run_backtest`, which launches POST /simulate and
polls until the result is ready. Change PORTFOLIO to your own holdings; weights need not sum to 1.

Needs: INDEXONE_API_KEY. The run counts as one backtest against your plan (the free plan has 5 a month).
Nothing live is created.

    python examples/backtest_portfolio.py
"""

import indexone

PORTFOLIO = [
    {"symbol": "AAPL.US", "weight": 0.4},
    {"symbol": "MSFT.US", "weight": 0.3},
    {"symbol": "GOOGL.US", "weight": 0.3},
]


def portfolio_index(name, rows, start_time="2019-12-31 00:00:00", cron="0 0 1 1,4,7,10 *"):
    """The `personal_portfolio` workflow for `rows` of symbol and weight, publishing price and total return
    (total return is the default `value`). `cron` is the rebalance schedule: quarterly, monthly
    '0 0 1 * *' or annually '0 0 1 1 *'."""
    return {
        "name": name,
        "start_time": start_time,
        "run_at_start": True,
        "start_value": 1000,
        "start_divisor": 1,
        "timezone": "US/Eastern",
        "eod_time": "16:00:00",
        "exchange_calendar": "XNYS",
        "default_operations": {
            "create_index_value_eod_default": {
                "value_series": [{"id": "value_pr"}, {"id": "value_tr", "dividend_policy": "pro_rata", "default": True}]
            },
            "create_index_corporate_actions_default": {},
        },
        "operations": [
            {"id": "rebal_trigger", "operation": "trigger", "parameters": {
                "cron": cron, "alignment_enabled": True, "align_time": True, "trading_calendar": "XNYS",
                "trading_day": "preceding", "session_time": "close"}},
            {"id": "portfolio", "operation": "map_identifiers", "parameters": {"data": rows},
             "input": [{"$ref": "rebal_trigger"}]},
            {"id": "universe", "operation": "create_index_universe",
             "parameters": {"universe": {"$ref": "portfolio.output#id"}}, "input": [{"$ref": "portfolio"}]},
            {"id": "weights", "operation": "create_index_weighting", "parameters": {
                "data": {"$ref": "portfolio.output"}, "weighting_type": "proportional",
                "id_attribute": "id", "weight_attribute": "weight"}, "input": [{"$ref": "portfolio"}]},
            {"id": "holdings", "operation": "create_index_holdings",
             "parameters": {"weighting": {"$ref": "weights.output"}}, "input": [{"$ref": "weights"}]},
        ],
    }


if __name__ == "__main__":
    result = indexone.Client().run_backtest(portfolio_index("My Portfolio", PORTFOLIO))
    print(f"{result['name']}: {result['start']['time']} to {result['end']['time']}")
    print(f"{result['start']['value']:.2f} -> {result['end']['value']:.2f} "
          f"({result['cumulative_return']:+.1%} total return)")
    for error in result["errors"]:
        print("warning:", error)
