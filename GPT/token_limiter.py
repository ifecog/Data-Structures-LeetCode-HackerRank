import time
import threading

class TokenBucket:
    def __init__(self, capacity: int, fill_rate: int):
        self.capacity = capacity
        self.fill_rate = fill_rate
        self.tokens = float(capacity) # current tokens
        self.last_refill = time.monotonic()
        self.lock = threading.Lock()
        
    def _refill(self, curr_time):
        elapsed_time = curr_time - self.last_refill
        
        new_tokens = elapsed_time * self.fill_rate
        
        self.tokens = min(float(self.capacity), self.tokens + new_tokens)

    def allow(self, amount: int = 1):
        with self.lock:
            now = time.monotonic()
            self._refill(now)
            
            if self.tokens >= amount:
                self.tokens -= amount
                self.last_refill = now
                return True
            
            return False