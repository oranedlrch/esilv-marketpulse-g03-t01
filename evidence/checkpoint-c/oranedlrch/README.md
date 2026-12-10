# Checkpoint C

## Student

- Name: Orane Delaroche
- GitHub: @oranedlrch

## Contribution

- Branch: docs/checkpoint-c-orane
- Terminal and dashboard validation
- Dependency verification
- Reproducibility testing
- Individual checkpoint documentation

## Work completed

- Checked the project dependencies in requirements.txt.
- Reviewed the installation and execution instructions in the README.
- Verified that the terminal and dashboard displayed consistent results.
- Checked that the dashboard used the shared market snapshot without duplicating financial calculations.
- Verified that both series started at 100 on the comparison chart.
- Tested the application from a fresh clone of main using a virtual environment on macOS.
- Prepared the individual evidence for Checkpoint C.

## Main difficulty

The main difficulty was making sure that the application could run
independently of the packages already installed in my Anaconda environment.

I created a new virtual environment and installed the dependencies
from requirements.txt to check that the project worked correctly
from a fresh installation.

## Reproducibility

Tested the final application from a fresh clone of main
at commit ea4fa00 on macOS using VS Code.

Commands:

```bash
cd /tmp
git clone -b main https://github.com/oranedlrch/esilv-marketpulse-g03-t01.git marketpulse-repro
cd marketpulse-repro
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python src/main.py
python src/dashboard.py
```

Both applications ran successfully using Bloomberg stage - APPROVED_SAMPLE.
The terminal and dashboard displayed the same financial results.

Results:

- Instrument: AAPL - Apple Inc.
- Benchmark: SP500 - S&P 500
- Lookback: 1 month
- Interval: Daily
- Aligned sessions: 21
- AAPL return: +6.48%
- SP500 return: +2.15%
- Relative performance: +4.33 percentage points

## Evidence

- 01_final_market_data.png
- 02_dash_dashboard.png
- 04_reproducible_run.png

The evidence for 03_final_pull_request.png remains to be confirmed.