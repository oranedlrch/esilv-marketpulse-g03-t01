import plotly.graph_objects as go
from dash import Dash, dcc, html

from main import build_market_snapshot

app = Dash(__name__)
snapshot = build_market_snapshot()
provider = snapshot["provider"]
lookback = snapshot["lookback"]
interval = snapshot["interval"]
instrument = snapshot["instrument"]
benchmark = snapshot["benchmark"]
instrument_return = snapshot["instrument_return"]
benchmark_return = snapshot["benchmark_return"]
relative_performance = snapshot["relative_performance"]
instrument_base_100 = snapshot["instrument_base_100"]
benchmark_base_100 = snapshot["benchmark_base_100"]
context = html.Div(
    [
        html.P(f"Provider: {provider}"),
        html.P(f"Instrument: {instrument['ticker']} - {instrument['name']}"),
        html.P(f"Benchmark: {benchmark['ticker']} - {benchmark['name']}"),
        html.P(f"Lookback: {lookback}"),
        html.P(f"Interval: {interval}"),
    ]
)
performance = html.Div(
    [
        html.Div([html.H3("Instrument Return"), html.P(f"{instrument_return:+.2f}%")]),
        html.Div([html.H3("Benchmark Return"), html.P(f"{benchmark_return:+.2f}%")]),
        html.Div([html.H3("Relative Performance"), html.P(f"{relative_performance:+.2f} pts")]),
    ]
)
instrument_dates = []
instrument_values = []
for row in instrument_base_100:
    instrument_dates.append(row["date"])
    instrument_values.append(row["value"])
benchmark_dates = []
benchmark_values = []
for row in benchmark_base_100:
    benchmark_dates.append(row["date"])
    benchmark_values.append(row["value"])
figure = go.Figure()
figure.add_trace(
    go.Scatter(x=instrument_dates, y=instrument_values, mode="lines", name=instrument["ticker"])
)
figure.add_trace(
    go.Scatter(x=benchmark_dates, y=benchmark_values, mode="lines", name=benchmark["ticker"])
)
figure.update_layout(
    title="Instrument vs Benchmark - Base 100", xaxis_title="Date", yaxis_title="Base 100"
)
app.layout = html.Div([html.H1("MarketPulse"), context, performance, dcc.Graph(figure=figure)])
if __name__ == "__main__":
    app.run()
