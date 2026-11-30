# Checkpoint C

## Student

- Name: Grégoire Mouro
- GitHub: @Lagouze

## Contribution

- Branches:
  - docs/bloomberg-mapping
  - feature/bloomberg-provider
  - fix/td10-core-structure
  - feature/dash-dashboard
  - feature/final-integration
- Main commits:
  - d05e3ce
  - f0a366b
  - 333d4e6
  - 03ea023
  - 583b437
- Pull Requests: #9, #11, #13
- Reviewed Pull Request: #12

## Work completed

- Defined the Bloomberg access mode and identifiers.
- Implemented the shared market snapshot.
- Completed the provider package structure.
- Added the base-100 comparison chart.
- Reviewed the Dash dashboard.
- Finalized the project README.
- Managed the final integration Pull Request.

## Main difficulty

Keeping the terminal and dashboard consistent by using
the same market snapshot without duplicating financial
calculations.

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

The final Pull Request screenshot shows PR #13.