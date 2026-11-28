from dash import Dash,html
from main import build_market_snapshot

app=Dash(__name__)
snapshot=build_market_snapshot()
app.layout=html.Div([html.H1("MarketPulse"),html.P("Instrument vs Benchmark market comparison")])
if __name__=="__main__":
    app.run()