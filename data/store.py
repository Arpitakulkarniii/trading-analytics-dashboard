from collections import deque

MAX_LEN = 300

btc_prices = deque(maxlen=MAX_LEN)
eth_prices = deque(maxlen=MAX_LEN)

def add_price(symbol, price):
    if symbol == "btcusdt":
        btc_prices.append(price)
    elif symbol == "ethusdt":
        eth_prices.append(price)

def get_prices():
    return list(btc_prices), list(eth_prices)
