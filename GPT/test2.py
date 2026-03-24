import time
import threading


class TokenBucket:
    def __init__(self, capacity: int, fill_rate: int):
        self.capacity = capacity
        self.fill_rate = fill_rate
        self.tokens = capacity
        self.last_refill = time.monotonic()
        self.lock = threading.Lock()
        
    def _refill(self):
        now = time.monotonic
        elapsed = now - self.last_refill
        self.last_refill = now
        
        self.tokens = min(
            self.capacity,
            self.tokens + (elapsed * self.fill_rate)
        )
    
    def  allow(self, amount=1):
        with self.lock:
            self._refill()
            
            if self.tokens >= amount:
                self.tokens -= amount
                return True
            
            return False