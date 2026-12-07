"""Backtest a top-N sector basket: the 20 largest US-listed technology companies, market-cap weighted with a
10% cap per name.

Shows: the platform's `capped_tech_50` example wiring (core_securities_reference -> i1_core_quote ->
top_n filter -> create_index_weighting with `constraints`) resized to 20 names, quarterly. It first previews
today's selection with `Client.execute` (the selection operations run once, persisting nothing), then
backtests the whole index with `Client.run_backtest`. Change SECTOR, SIZE or CAP to make another basket.

Needs: INDEXONE_API_KEY. The backtest counts as one against your plan; the preview does not.

    python examples/theme_basket.py
"""

import indexone

SECTOR, SIZE, CAP = "Technology", 20, 0.10

TRIGGER = {"id": "trig", "operation": "trigger", "parameters": {
    "cron": "0 0 1 1,4,7,10 *", "alignment_enabled": True, "align_time": True, "trading_calendar": "XNYS",
    "trading_day": "preceding", "session_time": "close"}}
SELECTION = [
    {"id": "ref", "operation": "core_securities_reference", "parameters": {
        "filters": [{"field": "mic", "operator": "in", "value": ["XNYS", "XNAS", "TXSE"]},
                    {"field": "security_type", "operator": "eq", "value": "Common Stock"},
                    {"field": "sector", "operator": "eq", "value": SECTOR}],
        "attributes": ["id", "symbol", "name"]}, "input": [{"$ref": "trig"}]},
    {"id": "px", "operation": "i1_core_quote", "parameters": {
        "data": {"$ref": "ref.output#id"}, "date": {"$ref": "context.request_context.time"},
        "attributes": ["marketCap"]}, "input": [{"$ref": "ref"}]},
    {"id": "joined", "operation": "join", "parameters": {
        "data_left": {"$ref": "px.output"}, "data_right": {"$ref": "ref.output"}, "on": "id", "how": "left"},
     "input": [{"$ref": "px"}, {"$ref": "ref"}]},
    {"id": "top", "operation": "filter", "parameters": {
        "data": {"$ref": "joined.output"}, "filters": [{"field": "marketCap", "operator": "top_n", "value": SIZE}]},
     "input": [{"$ref": "joined"}]},
]
INDEX = {
    "name": f"US {SECTOR} {SIZE}, {CAP:.0%} capped",
    "start_time": "2019-12-31 00:00:00",
    "run_at_start": True,
    "start_value": 1000,
    "start_divisor": 1,
    "timezone": "US/Eastern",
    "eod_time": "16:00:00",
    "exchange_calendar": "XNYS",
    "operations": [TRIGGER, *SELECTION,
        {"id": "universe", "operation": "create_index_universe",
         "parameters": {"universe": {"$ref": "top.output#id"}}, "input": [{"$ref": "top"}]},
        {"id": "weights", "operation": "create_index_weighting", "parameters": {
            "data": {"$ref": "top.output"}, "weighting_type": "proportional", "id_attribute": "id",
            "weight_attribute": "marketCap", "constraints": [{"scope": "security", "max": CAP}]},
         "input": [{"$ref": "top"}]},
        {"id": "holdings", "operation": "create_index_holdings",
         "parameters": {"weighting": {"$ref": "weights.output"}}, "input": [{"$ref": "weights"}]},
    ],
}

if __name__ == "__main__":
    client = indexone.Client()

    # The selection as of now: the scheduled trigger swapped for one that runs at once.
    top = client.execute([{"id": "trig", "operation": "manual_trigger", "parameters": {}}, *SELECTION])["top"]
    members = sorted(zip(top["marketCap"], top["symbol"], top["name"]), reverse=True)
    print(f"Today's {len(members)} largest US {SECTOR} companies:")
    for cap, symbol, name in members:
        print(f"  {symbol:<10} {name or '':<40.40} {cap / 1e9:>9,.0f} bn")

    result = client.run_backtest(INDEX)
    print(f"\n{result['name']}: {result['start']['time']} to {result['end']['time']}, "
          f"{result['cumulative_return']:+.1%}")
