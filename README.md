# Drift-band rebalance engine

Compares current market values with target weights. If every weight is inside the band, it does nothing. If one name drifts through the band, it proposes the signed cash trades that restore the targets. Trade amounts sum to zero when targets sum to one, so the plan funds buys with sells.

Hiring signal: a portfolio rule with an explicit no-trade zone, which is how real rebalancing policies avoid churn.

This is a focused companion to the [Investment Portfolio Management Platform](https://github.com/pruds1/Investment-Portfolio-Management-Platform). That project is the full ledger and desk. This repository isolates one skill so a reviewer can read the code and the tests in one sitting.

## Run the tests

```bash
python -m pip install -e ".[dev]"
pytest
```

Synthetic inputs only. Not investment, tax, or trading advice.
