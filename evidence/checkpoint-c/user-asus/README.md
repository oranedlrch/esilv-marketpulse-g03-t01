# Checkpoint C

## Student

- Name: Nathan Droussé
- GitHub: @user-asus

## Contribution

- Branches:
  - docs/bloomberg-mapping
  - feature/bloomberg-provider
  - feature/dash-dashboard
- Main commits:
  - ac76407
  - b07b411
  - b884e44
  - 648b79d
- Pull Request: #12
- Reviewed Pull Requests: #10, #11

## Work completed

- Prepared the Bloomberg provider handoff.
- Implemented the normalization of Bloomberg sample data.
- Initialized the Dash application.
- Assembled the final dashboard layout.
- Verified the direct Python dependencies.
- Performed clean-environment reproducibility tests.
- Checked the final integration changes before merge.

## Main difficulty

Normalizing Bloomberg observations and ensuring that
the dashboard could run with the required dependencies
in a clean Python environment.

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

The final Pull Request screenshot shows PR #12.