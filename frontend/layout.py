# frontend/layout.py
import streamlit as st


def header():
    st.title("📊 Trading Analytics Dashboard")
    st.markdown("Real-time crypto analytics using Binance WebSocket data")


def metrics(last_price, spread, zscore):
    c1, c2, c3 = st.columns(3)
    c1.metric("Last Price", f"{last_price:.2f}")
    c2.metric("Spread", f"{spread:.4f}")
    c3.metric("Z-Score", f"{zscore:.2f}")
