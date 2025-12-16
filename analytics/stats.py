import numpy as np
import pandas as pd

def compute_zscore(series, window=30):
    if series is None or len(series) < window:
        return 0.0

    s = series[-window:]
    mean = s.mean()
    std = s.std()

    if std == 0 or np.isnan(std):
        return 0.0

    return float((s.iloc[-1] - mean) / std)
