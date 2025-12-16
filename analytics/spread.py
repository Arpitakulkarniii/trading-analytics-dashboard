import pandas as pd


def compute_spread(series_y: pd.Series, series_x: pd.Series, beta: float):
    """
    Spread = y - beta * x
    """
    if beta is None:
        return None

    spread = series_y - beta * series_x
    return spread.dropna()
