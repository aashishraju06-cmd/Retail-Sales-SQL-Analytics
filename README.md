# Retail Sales SQL Analytics

[![Project checks](https://github.com/aashishraju06-cmd/Retail-Sales-SQL-Analytics/actions/workflows/ci.yml/badge.svg)](https://github.com/aashishraju06-cmd/Retail-Sales-SQL-Analytics/actions/workflows/ci.yml)

A reproducible analyst workflow that generates synthetic retail transactions, loads them into SQLite, and uses SQL aggregations, a CTE, `LAG()`, and `RANK()` to calculate monthly revenue, gross profit, month-over-month change, and product rankings.

## Run it

Requires Python 3.9 or later. From the repository root:

```bash
python generate_data.py
python run_analysis.py
```

The scripts create `data/sales.csv` locally when it does not exist. The dataset is deterministic and synthetic; it does not represent a real company or customers.

## Verify

```bash
python -m unittest discover -s . -p "test_*.py"
```

GitHub Actions runs the analysis and test suite on pushes and pull requests.

## Analyst questions

- Which months generated the most revenue and gross profit?
- How did revenue change from the previous month?
- Which products rank highest by revenue?
- How would the results change if returns or discounts were added?
