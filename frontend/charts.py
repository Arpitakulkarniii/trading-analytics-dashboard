import plotly.graph_objects as go

def price_chart(price_series, title="Price"):
    fig = go.Figure()
    fig.add_trace(
        go.Scatter(
            x=price_series.index,
            y=price_series.values,
            mode="lines",
            name=title
        )
    )
    fig.update_layout(height=350)
    return fig
