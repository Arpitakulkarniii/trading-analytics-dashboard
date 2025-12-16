import asyncio
import json
from datetime import datetime, timezone
import websockets


class BinanceWebSocketClient:
    def __init__(self, symbols, tick_store):
        self.symbols = symbols
        self.tick_store = tick_store

    async def _listen_symbol(self, symbol: str):
        url = f"wss://stream.binance.com:9443/ws/{symbol}@trade"

        while True:
            try:
                async with websockets.connect(url, ping_interval=20) as ws:
                    print(f"[WS] Connected: {symbol}")

                    async for message in ws:
                        data = json.loads(message)

                        tick = {
                            "symbol": symbol,
                            "price": float(data["p"]),
                            "size": float(data["q"]),
                            "ts": datetime.fromtimestamp(
                                data["T"] / 1000, tz=timezone.utc
                            ),
                        }

                        self.tick_store.add_tick(tick)

            except Exception as e:
                print(f"[WS] {symbol} error: {e}. Reconnecting...")
                await asyncio.sleep(5)

    async def start(self):
        tasks = [
            asyncio.create_task(self._listen_symbol(symbol))
            for symbol in self.symbols
        ]
        await asyncio.gather(*tasks)

    def run(self):
        asyncio.run(self.start())
