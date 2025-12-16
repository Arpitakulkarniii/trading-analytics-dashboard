import numpy as np
import pandas as pd
import statsmodels.api as sm


def compute_hedge_ratio(series_y: pd.Series, series_x: pd.Series):
    """
    OLS regression:
    y = beta * x + error
    Returns beta (hedge ratio)
    """
    df = pd.concat([series_y, series_x], axis=1).dropna()
    if len(df) < 10:
        return None

    y = df.iloc[:, 0]
    x = df.iloc[:, 1]

    x = sm.add_constant(x)
    model = sm.OLS(y, x).fit()

    beta = model.params.iloc[1]
    return beta
