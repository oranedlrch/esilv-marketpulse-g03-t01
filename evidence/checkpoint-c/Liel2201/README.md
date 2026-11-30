# Checkpoint C

## Student

- Name: Liel Karotchi
- GitHub: @Liel2201

## Contribution

- Branches:
  - docs/bloomberg-mapping
  - feature/bloomberg-provider
  - feature/dash-dashboard
  - feature/final-integration
- Main commits:
  - e1e1ffe
  - 7aca1a8
  - 344c340
  - 1fe0fb1
- Pull Request: #10
- Reviewed Pull Requests: #9, #13

## Work completed

- Mapped Bloomberg sample fields to canonical fields.
- Implemented the loading of the Bloomberg approved sample.
- Added market context and performance indicators to Dash.
- Updated the configuration to match the final provider.
- Reviewed the Bloomberg mapping and final integration
  Pull Requests.

## Main difficulty

Understanding the Bloomberg sample structure and ensuring
that its fields matched the canonical market data format.

## Reproducibility

Tested the final application from a fresh clone of main
at commit 8b56356 in GitHub Codespaces.

Commands:

```bash
git clone https://github.com/oranedlrch/esilv-marketpulse-g03-t01.git marketpulse-final
cd marketpulse-final
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python src/main.py
python src/dashboard.py
```

Both applications ran successfully using Bloomberg
stage - APPROVED_SAMPLE.

Results:

- Aligned sessions: 21
- AAPL return: +6.48%
- SP500 return: +2.15%
- Relative performance: +4.33 percentage points

## Evidence

- 01_final_market_data.png
- 02_dash_dashboard.png
- 03_final_pull_request.png
- 04_reproducible_run.png

The final Pull Request screenshot shows PR #10.