from ingestion.websocket_client import BinanceWebSocketClient
from storage.tick_store import TickStore
from resampling.resampler import Resampler

import threading
import time


def main():
    symbols = ["btcusdt", "ethusdt"]

    tick_store = TickStore(retention_minutes=10)
    resampler = Resampler(tick_store)

    ws_client = BinanceWebSocketClient(symbols, tick_store)

    # Run WebSocket ingestion in background thread
    ws_thread = threading.Thread(target=ws_client.run, daemon=True)
    ws_thread.start()

    print("Ingestion started. Waiting for data...\n")

    while True:
        time.sleep(10)

        # ---- Tick-level check ----
        for sym in tick_store.get_symbols():
            ticks = tick_store.get_ticks(sym)
            if ticks:
                print(
                    f"{sym.upper()} | ticks={len(ticks)} | last price={ticks[-1]['price']}"
                )

        # ---- Resampled bars check ----
        bars = resampler.get_bars("btcusdt", "1m")
        if not bars.empty:
            print("\nBTCUSDT 1m bars:")
            print(bars.tail(3))
            print("-" * 50)


if __name__ == "__main__":
    main()
from analytics.regression import compute_hedge_ratio
from analytics.spread import compute_spread
from analytics.stats import compute_zscore, rolling_correlation

bars_a = resampler.get_bars("btcusdt", "1m")
bars_b = resampler.get_bars("ethusdt", "1m")

if not bars_a.empty and not bars_b.empty:
    series_a = bars_a.set_index("ts")["price"]
    series_b = bars_b.set_index("ts")["price"]

    beta = compute_hedge_ratio(series_a, series_b)
    spread = compute_spread(series_a, series_b, beta)
    zscore = compute_zscore(spread, window=20)
    corr = rolling_correlation(series_a, series_b, window=20)

    print(f"Hedge Ratio (beta): {beta}")
    if zscore is not None:
        print(f"Latest Z-score: {zscore.dropna().iloc[-1]}")
