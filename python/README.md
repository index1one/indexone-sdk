# Index One Python SDK

Build, backtest and run custom indices on [Index One](https://indexone.io) from Python.

The package has two layers:

- `indexone.generated`: a typed client for **every** endpoint of the REST API, generated from the public
  [OpenAPI spec](https://indexone.io/openapi.json) and regenerated in CI so it cannot drift.
- `indexone.Client`: works with every generated function and adds helpers for the common jobs:
  `run_backtest`, `execute` and `deploy`.

Full documentation: [indexone.io/docs](https://indexone.io/docs). Runnable examples:
[`examples/`](https://github.com/index1one/indexone-sdk/tree/main/examples).

## Install

```bash
pip install indexone
```

Python 3.11 or later.

## Authenticate

Create a team API key in the console under Team → API keys (or [over the API, with no
console](https://indexone.io/docs/start/authentication#getting-an-api-key-without-the-console)), then:

```bash
export INDEXONE_API_KEY=your-key
```

```python
import indexone

client = indexone.Client()  # or indexone.Client("your-key")
```

The key acts as your team: it covers backtests, running operations, deploying, reading `/query`, and
managing your workflows, datasets and deliveries. Only the account endpoints (your profile, team settings,
billing, invites and keys) also need a signed-in user's id token, which the client sends raw in
`Authorization` (no `Bearer ` prefix):

```python
from indexone.generated.api.authentication import sign_in
from indexone.generated.models import SignInBody

tokens = sign_in.sync(client=client, body=SignInBody(username="you@example.com", password="..."))
client = indexone.Client(id_token=tokens.id_token)  # expires after tokens.expires_in seconds
```

## Backtest an index

An index is a workflow: a graph of operations from the [operation catalog](https://indexone.io/docs/agents/operations).
`run_backtest` launches it over history and waits for the result. Nothing live is created.

```python
result = client.run_backtest(index_parameters)  # POST /simulate, then polls the result
print(result["cumulative_return"], result["values"][-1])
```

See [Build and backtest an index](https://indexone.io/docs/develop/build-and-backtest) for the workflow format.

## Read an index

`execute` runs operations once and returns each output by id. The index read operations work with the key
alone, for your own indices and for public ones:

```python
out = client.execute([
    {"id": "values", "operation": "get_index_values",
     "parameters": {"id": "idx_bp1kRGFWii1j", "format": "dict",
                    "filters": [{"field": "time", "operator": "gte", "value": "2026-11-01"}]}},
])
for row in out["values"]:
    print(row["time"], row["value"])
```

`indexone.generated.api.data_query.query_table` reads your own indices' tables
(`GET /query`); see [Pull live index data](https://indexone.io/docs/develop/pull-index-data).

## Deploy a live index

```python
index = client.deploy(index_parameters)  # waits until the index is live
print(index["id"], index["stage"])
```

Deploying backtests the workflow over its history, persists it and schedules it to calculate every session.
It takes one of your team's live-index slots. See [Publish a benchmark](https://indexone.io/docs/develop/benchmarks).

## Everything else: the generated client

Each endpoint is a module `indexone.generated.api.<tag>.<operation>` with `sync`, `sync_detailed`,
`asyncio` and `asyncio_detailed` functions; request and response models are in `indexone.generated.models`.

```python
from indexone.generated.api.data_query import query_table
from indexone.generated.models import QueryTableOrder, QueryTableTable

# The latest holdings of one of your indices.
page = query_table.sync(client=client, table=QueryTableTable.INDEX_HOLDINGS, pk="idx_...",
                        order=QueryTableOrder.DESCENDING, limit=1, map_symbols=True)
print(page.items[0].to_dict())
```

Generated functions return the parsed model for each status the spec documents (`sync`) or the whole
response (`sync_detailed`); pass `raise_on_unexpected_status=True` to `Client` to raise on any other.
The helpers raise `indexone.IndexOneError`, carrying the HTTP `status` and the decoded `body`.

## Regenerating

`src/indexone/generated` is never edited by hand. To regenerate it from the live spec:

```bash
cd python
pip install --group generate   # openapi-python-client and ruff, pinned in pyproject.toml
curl -fsSL https://indexone.io/openapi.json -o ../openapi.json
openapi-python-client generate --path ../openapi.json --config openapi-python-client.yaml \
  --meta none --output-path src/indexone/generated --overwrite
```

CI runs the same steps on every push and pull request, and daily, and fails if the result differs from what
is committed. When it does, regenerate, review the diff and commit it with the new `openapi.json`.

## Development

```bash
cd python
pip install -e . --group test
pytest
```

## Licence

MIT
