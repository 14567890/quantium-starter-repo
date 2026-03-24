import dash
from dash import dcc, html, Input, Output
import pandas as pd
import plotly.express as px

df = pd.read_csv("output.csv")
df["date"] = pd.to_datetime(df["date"])
df = df.sort_values("date")

app = dash.Dash(__name__)

app.layout = html.Div([

    html.H1("Pink Morsel Sales Visualiser",
        style={
            "textAlign": "center",
            "color": "#ff69b4",
            "fontFamily": "Arial",
            "padding": "20px",
            "backgroundColor": "#1a1a2e",
            "margin": "0"
        }
    ),

    html.Div([
        html.Label("Filter by Region:",
            style={"color": "white", "fontFamily": "Arial", "fontSize": "18px"}
        ),
        dcc.RadioItems(
            id="region-filter",
            options=[
                {"label": " North", "value": "north"},
                {"label": " East",  "value": "east"},
                {"label": " South", "value": "south"},
                {"label": " West",  "value": "west"},
                {"label": " All",   "value": "all"},
            ],
            value="all",
            inline=True,
            style={"color": "white", "fontFamily": "Arial", "fontSize": "16px", "gap": "20px"}
        ),
    ], style={
        "backgroundColor": "#16213e",
        "padding": "20px 40px",
        "display": "flex",
        "alignItems": "center",
        "gap": "20px"
    }),

    dcc.Graph(id="sales-chart"),

], style={"backgroundColor": "#0f3460", "minHeight": "100vh", "margin": "0"})


@app.callback(
    Output("sales-chart", "figure"),
    Input("region-filter", "value")
)
def update_chart(region):
    if region == "all":
        filtered = df.groupby("date")["sales"].sum().reset_index()
    else:
        filtered = df[df["region"] == region].groupby("date")["sales"].sum().reset_index()

    fig = px.line(
        filtered,
        x="date",
        y="sales",
        title=f"Pink Morsel Sales Over Time ({region.capitalize()})",
        labels={"date": "Date", "sales": "Sales ($)"},
        template="plotly_dark"
    )

    fig.add_vline(
        x=pd.Timestamp("2021-01-15").timestamp() * 1000,
        line_dash="dash",
        line_color="#ff69b4",
        annotation_text="Price Increase",
        annotation_position="top right"
    )

    fig.update_traces(line_color="#ff69b4")
    return fig


if __name__ == "__main__":
    app.run(debug=True)
