import pandas as pd


class Resampler:
    """
    Resamples tick data into time-based bars.
    Supported timeframes: '1s', '1m', '5m'
    """

    def __init__(self, tick_store):
        self.tick_store = tick_store

    def get_bars(self, symbol: str, timeframe: str) -> pd.DataFrame:
        """
        Returns resampled bars for a symbol and timeframe.

        timeframe: '1s', '1m', '5m'
        """
        ticks = self.tick_store.get_ticks(symbol)
        if not ticks:
            return pd.DataFrame()

        df = pd.DataFrame(ticks)

        # ---- Ensure timezone-aware datetime index ----
        df["ts"] = pd.to_datetime(df["ts"], utc=True)
        df.set_index("ts", inplace=True)

        # ---- Canonical resample rules (no deprecated aliases) ----
        rule_map = {
            "1s": "1s",
            "1m": "1min",
            "5m": "5min",
        }

        rule = rule_map.get(timeframe)
        if rule is None:
            raise ValueError(f"Unsupported timeframe: {timeframe}")

        # ---- Resampling ----
        bars = (
            df.resample(rule)
            .agg(
                price=("price", "last"),
                volume=("size", "sum"),
            )
            .dropna()
            .reset_index()
        )

        bars["symbol"] = symbol
        return bars
