from collections import defaultdict, deque
from datetime import datetime, timezone, timedelta
import threading


class TickStore:
    def __init__(self, retention_minutes=10):
        self.retention_minutes = retention_minutes
        self.store = defaultdict(deque)
        self.lock = threading.Lock()

    def add_tick(self, tick):
        symbol = tick["symbol"]
        with self.lock:
            self.store[symbol].append(tick)
            self._cleanup(symbol)

    def get_ticks(self, symbol):
        with self.lock:
            return list(self.store[symbol])

    def _cleanup(self, symbol):
        cutoff = datetime.now(timezone.utc) - timedelta(
            minutes=self.retention_minutes
        )
        dq = self.store[symbol]
        while dq and dq[0]["ts"] < cutoff:
            dq.popleft()
