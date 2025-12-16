Trading Analytics Dashboard

A real-time crypto trading analytics dashboard built using Binance WebSocket data, Python, and Streamlit.  
The application ingests live tick data, resamples it into time-based bars, performs statistical analytics (hedge ratio, spread, z-score), and visualizes everything in an interactive dashboard.

Features

- Real-time price ingestion via Binance WebSockets  
- Tick-level data resampled into time-based bars (1m)  
- Statistical analytics:
  - Hedge Ratio (OLS Regression)
  - Spread calculation
  - Z-score computation
- Interactive dashboard using Streamlit & Plotly  
- Thread-safe in-memory data storage  
- Auto-reconnecting WebSocket client  



Architecture Overview

The system follows a layered architecture:

1. Ingestion Layer – Receives real-time trade data from Binance
2. Storage Layer – Stores tick data with a retention policy
3. Resampling Layer – Converts ticks into OHLC-style bars
4. Analytics Layer – Computes hedge ratio, spread, and z-score
5. Frontend Layer – Visualizes data using Streamlit


Project Structure


trading_analytics_app/
│
├── analytics/
│   ├── regression.py      # Hedge ratio using OLS
│   ├── spread.py          # Spread calculation
│   ├── stats.py           # Z-score & rolling stats
│
├── ingestion/
│   └── websocket_client.py  # Binance WebSocket client
│
├── storage/
│   └── tick_store.py        # Thread-safe tick storage
│
├── resampling/
│   └── resampler.py         # Tick → bar resampling
│
├── frontend/
│   ├── app.py               # Streamlit entry point
│   ├── dashboard.py         # Dashboard logic
│   ├── layout.py            # UI layout & metrics
│   └── charts.py            # Plotly charts
│
├── main.py                  
├── requirements.txt
└── README.md

 
 
 Installation & Setup

1️⃣ Clone the repository

git clone https://github.com/Arpitakulkarniii/trading-analytics-dashboard.git
cd trading_analytics_app


2️⃣ Create virtual environment (recommended)


python -m venv venv
venv\Scripts\activate   # Windows


3️⃣ Install dependencies


pip install -r requirements.txt


▶️ Running the Application

Start the Streamlit dashboard:


streamlit run frontend/app.py

Then open your browser at:
http://localhost:8501

📈 Analytics Explained
Hedge Ratio

Computed using OLS regression:


BTC_price = β × ETH_price + error


Spread
Spread = BTC_price − β × ETH_price

 Z-Score

Measures how far the current spread deviates from its rolling mean:

Z = (Spread − Mean) / Std


 🛠 Tech Stack

* Python 3.12
* Streamlit
* Plotly
* Pandas, NumPy
* Statsmodels
* WebSockets


 Future Enhancements

* Trade signal generation
* Backtesting engine
* Persistent storage (PostgreSQL / Redis)
* Alert & notification system
* Docker deployment

