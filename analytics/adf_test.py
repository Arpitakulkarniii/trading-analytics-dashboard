from statsmodels.tsa.stattools import adfuller


def run_adf_test(series):
    """
    Returns ADF statistic and p-value
    """
    if len(series) < 20:
        return None

    result = adfuller(series.dropna())
    return {
        "adf_stat": result[0],
        "p_value": result[1],
        "critical_values": result[4]
    }
