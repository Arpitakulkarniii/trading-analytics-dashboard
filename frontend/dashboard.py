# frontend/dashboard.py
import streamlit as st
import time

from frontend.layout import header, metrics
from frontend.charts import price_chart

from analytics.regression import compute_hedge_ratio
from analytics.spread import compute_spread
from analytics.stats import compute_zscore


def render_dashboard():
    header()

    tick_store = st.session_state.tick_store
    resampler = st.session_state.resampler

    btc = resampler.get_bars("btcusdt", "1m")
    eth = resampler.get_bars("ethusdt", "1m")

    if btc.empty:
        st.warning("Waiting for live price data...")
        time.sleep(2)
        st.rerun()

    last_price = float(btc.iloc[-1]["price"])

    spread_val = 0.0
    zscore_val = 0.0

    if not eth.empty and len(btc) >= 30 and len(eth) >= 30:
        beta = compute_hedge_ratio(btc["price"], eth["price"])

        if beta is not None:
            spread = compute_spread(btc["price"], eth["price"], beta)
            zscore_val = compute_zscore(spread)

            if spread is not None:
                spread_val = float(spread.iloc[-1])

    metrics(
        last_price=last_price,
        spread=spread_val,
        zscore=zscore_val
    )

    # ✅ FIXED: render chart properly
    fig = price_chart(btc["price"], "BTCUSDT Price")
    st.plotly_chart(fig, use_container_width=True)
    st.caption(f"BTC bars: {len(btc)} | ETH bars: {len(eth)}")

    time.sleep(2)
    st.rerun()
