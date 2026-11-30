# ESILV MarketPulse

![Python](https://img.shields.io/badge/Python-3.x-3776AB.svg)
![ESILV](https://img.shields.io/badge/ESILV-A4-111827.svg)
![Dash](https://img.shields.io/badge/Dash-Plotly-008DE5.svg)

MarketPulse is a financial market data comparison application developed
for the ESILV A4 Python, Git and Linux course.

The application compares the performance of a financial instrument
with a benchmark using a terminal interface and a Dash dashboard.

## Market configuration

| Parameter | Value |
|---|---|
| Instrument | AAPL - Apple Inc. |
| Benchmark | SP500 - S&P 500 |
| Lookback | 1 month |
| Interval | Daily |
| Final provider | Bloomberg stage - APPROVED_SAMPLE |

## Data providers

MarketPulse supports three data sources:

- Local CSV and JSON files.
- Yahoo Finance through yfinance.
- Bloomberg reference sample data.

The final application uses Bloomberg stage - APPROVED_SAMPLE.

This mode uses the reference sample provided for the Bloomberg
teaching stage. It does not use a live Bloomberg connection and
does not require Bloomberg credentials.

The sample contains educational market data, not certified
historical market observations.

## Installation

Git, Python 3 and pip are required.

Clone the team repository:

```bash
git clone https://github.com/oranedlrch/esilv-marketpulse-g03-t01.git
cd esilv-marketpulse-g03-t01
```

Install the required dependencies:

```bash
python -m pip install -r requirements.txt
```

The direct dependencies are:

- yfinance
- dash
- plotly

An internet connection is required to clone the repository and
install dependencies. The default Bloomberg sample is stored locally.

## Run the terminal application

From the repository root:

```bash
python src/main.py
```

The terminal displays market data, period returns, relative
performance and base-100 results.

The default provider is Bloomberg APPROVED_SAMPLE.

## Run the dashboard

From the repository root:

```bash
python src/dashboard.py
```

Open the following address in a local browser:

http://127.0.0.1:8050/

In GitHub Codespaces, open the forwarded port 8050 in the browser.

The dashboard displays the market context, performance indicators
and a base-100 comparison chart.

Press Ctrl+C in the terminal to stop the server.

## Expected results

With the default Bloomberg reference sample:

| Indicator | Result |
|---|---|
| Aligned sessions | 21 |
| Instrument return | +6.48% |
| Benchmark return | +2.15% |
| Relative performance | +4.33 percentage points |
| AAPL final base 100 | 106.48 |
| SP500 final base 100 | 102.15 |

## Application structure

```text
src/
├── main.py
├── analytics.py
├── dashboard.py
└── providers/
    ├── __init__.py
    ├── yahoo_provider.py
    └── bloomberg_provider.py
```

- providers: acquire and normalize market data.
- analytics.py: align series and calculate financial indicators.
- main.py: build the shared market snapshot and display terminal results.
- dashboard.py: display the shared snapshot using Dash and Plotly.

The terminal and dashboard both use build_market_snapshot().
Financial calculations are not duplicated in the dashboard.

## Reproducibility

The application must be executed from the repository root.

A clean setup can be prepared in a new directory by cloning the
repository and installing dependencies from requirements.txt.

For an isolated Python environment on Linux or GitHub Codespaces,
run the following commands after cloning:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python src/main.py
python src/dashboard.py
```

Stop the dashboard with Ctrl+C before leaving the environment.

## Checkpoints and evidence

Individual checkpoint evidence is stored in the evidence directory.

- [Checkpoint A](evidence/checkpoint-a/)
- [Checkpoint B](evidence/checkpoint-b/)
- Checkpoint C: evidence/checkpoint-c/

Bloomberg field mapping is documented in
[docs/BLOOMBERG_FIELD_MAPPING.md](docs/BLOOMBERG_FIELD_MAPPING.md).

The official evidence requirements are available in the
[instructor repository](https://github.com/tawounfouet/esilv-marketpulse-starter/blob/main/docs/04_CHECKPOINTS_AND_EVIDENCE.md).

## Collaboration

The project follows the GitHub collaborative workflow:

```text
Branch -> Commit -> Push -> Pull Request -> Review -> Merge
```

Team information is available in [TEAM.md](TEAM.md).

No credentials or secrets should be committed to the repository.

---

Course: MESIFI472326 - Python, Git, Linux

School: ESILV - A4

Group: G03 - Team T01