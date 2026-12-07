# Examples

Runnable scripts for the common jobs. Install the SDK (`pip install indexone`, or `pip install -e python`
from this repository), set `INDEXONE_API_KEY` to a team API key, and run them from the repository root.

| Script | What it shows | Costs |
| --- | --- | --- |
| [`backtest_portfolio.py`](backtest_portfolio.py) | A personal portfolio of tickers and weights, rebalanced quarterly, backtested with `run_backtest` | 1 backtest |
| [`sixty_forty.py`](sixty_forty.py) | SPY.US 0.6 / AGG.US 0.4 against SPY.US: total return and maximum drawdown | 1 backtest |
| [`theme_basket.py`](theme_basket.py) | The 20 largest US technology companies, 10% capped: today's members with `execute`, then a backtest | 1 backtest |
| [`read_public_index.py`](read_public_index.py) | A public index's latest closes and largest holdings with `execute`, key only | none |
| [`deploy_live_index.py`](deploy_live_index.py) | Deploys a saved workflow as a live index with `deploy`, then reads its values with the generated `query_table`. Needs `--confirm`, `INDEXONE_EMAIL` and `INDEXONE_PASSWORD` | 1 live-index slot |

Backtests count against your plan (the free plan has 5 a month). Nothing but `deploy_live_index.py` creates
anything live. Each script's docstring says what it needs.

The workflows follow the platform's own examples (`personal_portfolio`, `capped_tech_50`); the
[operation catalog](https://indexone.io/docs/agents/operations) documents every operation they use.
