# Changelog

## 0.1.2

- `authentication.open_sandbox`: POST /sandboxes, an API key that works for 3 days with no account or sign-in.
- `authentication.confirm_sign_up` takes `claim`, which makes a sandbox the new account's team.
- Client regenerated from the current spec.

## 0.1.1

- `teams.team_billing`: POST /teams/{id}/billing, which opens checkout or the billing portal,
  subscribes with a payment token, changes or cancels a plan, and resumes one.
- Client regenerated from the current spec.

## 0.1.0

- First release: a client for every endpoint of the Index One REST API, generated from
  https://indexone.io/openapi.json, and `indexone.Client` with `run_backtest`, `execute` and `deploy`.
