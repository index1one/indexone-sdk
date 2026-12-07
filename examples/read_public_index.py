"""Read a public index's latest values and holdings.

Shows: `Client.execute` running the index read operations through POST /execute, which needs only the API
key: get_index_values for the last two weeks of closes, and get_index_holdings for today's book priced now
(`drift`), keyed by ticker (`category: "symbol"`) and cut to the 10 largest positions. `format: "dict"`
returns full-precision rows. Works for any public index, and for your own.

Needs: INDEXONE_API_KEY. Reads only; nothing is created.

    python examples/read_public_index.py                    # i1 60/40 Exposure Index
    python examples/read_public_index.py idx_bp1rYybrOiKl   # any other index id
"""

import sys
from datetime import date, timedelta

import indexone

index_id = sys.argv[1] if len(sys.argv) > 1 else "idx_bp1kRGFWii1j"  # i1 60/40 Exposure Index (featured)

out = indexone.Client().execute([
    {"id": "values", "operation": "get_index_values", "parameters": {
        "id": index_id, "format": "dict",
        "filters": [{"field": "time", "operator": "gte", "value": str(date.today() - timedelta(days=14))}]}},
    {"id": "holdings", "operation": "get_index_holdings", "parameters": {
        "id": index_id, "format": "dict", "drift": True, "category": "symbol", "limit": 10,
        "filters": [{"field": "time", "operator": "as_of"}]}},
])

print(f"{index_id}, latest closes (value is the default series):")
for row in out["values"]:
    print(f"  {row['time']}  {row['value']:>12,.2f}")

book = out["holdings"]
print(f"\nLargest holdings as of {book['time']}:")
for holding in book["holdings"]:
    print(f"  {holding['security']:<12} {holding['weight']:7.2%}")
