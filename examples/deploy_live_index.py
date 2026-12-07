"""Deploy a live index from a saved workflow, then read its daily values.

THIS CREATES A LIVE INDEX AND TAKES ONE OF YOUR TEAM'S LIVE-INDEX SLOTS (the free plan has one; past your
plan's limit the deploy is refused with 402). The index then calculates every session until you stop it
(generated `patch_workflow` with stage "stopped") or delete it. The script refuses to run without --confirm.

Shows: loading a saved workflow with the generated `get_workflow`, `Client.deploy` (POST /workflows, then polls until the
index is live; its history is backtested and stored on the way), and the generated `query_table`
(GET /query) reading the new index's latest daily values. The saved workflow stays as it is; the live index
gets a new id.

Needs: INDEXONE_API_KEY (your team's key, which acts as your team) and the idx_... id of a workflow saved in your
team, e.g. one built in Index Studio or with the AI index analyst.

    python examples/deploy_live_index.py idx_yourWorkflowId --confirm
"""

import argparse

import indexone
from indexone.generated.api.data_query import query_table
from indexone.generated.api.workflows import get_workflow
from indexone.generated.models import (
    QueryResponse,
    QueryTableOrder,
    QueryTableTable,
    Workflow,
)

parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
parser.add_argument("workflow_id", help="id of a workflow saved in your team (idx_...)")
parser.add_argument("--confirm", action="store_true", help="really create the live index")
args = parser.parse_args()
if not args.confirm:
    parser.error("this creates a live index in your team and uses a live-index slot; rerun with --confirm")

client = indexone.Client()

saved = get_workflow.sync(args.workflow_id, client=client)
if not isinstance(saved, Workflow):
    raise SystemExit(f"Could not load {args.workflow_id}: {saved}")
workflow = saved.to_dict()

print(f"Deploying {workflow['name']!r}; backtesting its history first, which can take a few minutes...")
index = client.deploy(workflow)
print(f"Live: {index['id']}")

page = query_table.sync(client=client, table=QueryTableTable.INDEX_VALUES_EOD, pk=index["id"],
                        order=QueryTableOrder.DESCENDING, limit=10)
if not isinstance(page, QueryResponse):
    raise SystemExit(f"Could not read values: {page}")
for row in page.items:
    point = row.to_dict()
    print(f"  {point['time']}  {point.get('value')}")
