# V0.2 validation checkpoint

Date: 8 December 2026. Scope: computational correctness and explicit modeling
boundaries, not empirical financial forecasting or an investment recommendation.

## Observed final checks

- **28 tests passed**; exact final test output is in `test_run.log`.
- 11 system identities, 37 numeric leaves and eight formula groups exported;
  variable ownership and formula dependency references resolve.
- Four marked synthetic scenarios executed, including insolvency before a later
  round, sale paths and a no-exit path with an unrealized mark.
- Fifteen conditional sensitivity cases executed; no new probabilities inferred.
- Cash, unpaid obligations and equity allocation reconcile; all-in investor cash
  reconciles to the dated flow ledger.
- Long-horizon conventional IRR uses a scaled exponential calculation to avoid
  solver-bracket overflow. Nonconventional flows remain explicitly unsolved.
- JSON output contains no NaN/Infinity; input/engine hashes match the result
  provenance. Python syntax and local documentation links were checked.
- Original V0.1 SHA-256 remains
  `decc1ae822d93986cb165fed7c29d099131cb844a0018d26f91e68fe8f7da9e3`.

Machine-readable evidence: `validation.json`. Full computed monthly paths:
`scenario_results.json`. Narrative: `WORKED_EXAMPLE.md`.

## Development correction retained

The initial 24 behavioral tests passed. While adding integration checks, two
missing-evidence assertions were accidentally placed in an unrelated test and
raised a test-code NameError. They were moved back to the evidence-gateway test;
the expanded suite passed. A subsequent long-horizon IRR numerical check was
added with the stable solver change; the final suite has 28 passing tests.
No observed company outcome or financial result was edited to obtain a pass.

## What remains OPEN

There are no real startup observations in this release. Synthetic probability
weights are demonstration assumptions. The recurring-customer response model,
funding availability, exit price and tax inputs require external evidence.
The registry's evidence validator is callable but automatic evidence-to-scenario
binding is not implemented. Multi-class rights, guarantees, adaptive funding,
portfolio risk and alternative business models need explicit scoped extensions.

Reopen computation on a conservation/unit/timing counterexample; reopen a
behavioral adapter on contradictory observed data. The next useful successor is
a real-data pilot with known investment terms and a stated investor frame.
