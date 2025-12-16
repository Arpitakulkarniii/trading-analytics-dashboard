# frontend/app.py
import sys
import os
import threading
import streamlit as st

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.append(ROOT_DIR)

from ingestion.websocket_client import BinanceWebSocketClient
from storage.tick_store import TickStore
from resampling.resampler import Resampler
from frontend.dashboard import render_dashboard

st.set_page_config(
    page_title="Trading Analytics Dashboard",
    layout="wide"
)

def start_backend():
    symbols = ["btcusdt", "ethusdt"]

    tick_store = TickStore(retention_minutes=10)
    resampler = Resampler(tick_store)

    ws = BinanceWebSocketClient(symbols, tick_store)
    t = threading.Thread(target=ws.run, daemon=True)
    t.start()

    st.session_state.tick_store = tick_store
    st.session_state.resampler = resampler

if "backend_started" not in st.session_state:
    start_backend()
    st.session_state.backend_started = True

render_dashboard()
