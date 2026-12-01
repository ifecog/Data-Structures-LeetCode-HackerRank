"""The Problem Statement
Imagine you are optimizing an internal monitoring daemon for Google Cloud Platform. You are given a continuous, live stream of server log entries arriving in real-time. Each log entry is structured as a tuple: (timestamp, service_name, latency_ms).

Write an interface/class ServiceMonitor that supports two operations:
log_entry(timestamp, service_name, latency_ms): Logs a new streaming data packet. Timestamps are guaranteed to arrive in strictly increasing chronological order.
get_top_services(timestamp, k): Returns the top K service names that have the highest total aggregate latency strictly within the trailing 1-hour window (the sliding time frame [timestamp - 3599, timestamp])."""

import threading
from collections import defaultdict, deque
from heapq import heappop, heappush
import time


class ServiceMonitor:
    def __init__(self):
        self.queue = deque()
        self.latency_map = defaultdict(int)
        self.current_time = None
        
    def log_entry(self, timestamp: int, service_name: str, latency_ms: int) -> None:
        if timestamp < 0:
            raise ValueError("Timestamp cannot be negative")
        if latency_ms <= 0:
            raise ValueError("Latency must be positive")
        if self.current_time and timestamp <= self.current_time:
            raise ValueError("Timestamp must be strictly increasing")
        
        self.queue.append((timestamp, service_name, latency_ms))
        self.latency_map[service_name] += latency_ms
        self.current_time = timestamp
    
    def _clean_expired(self, timestamp: int) -> None:
        while self.queue and timestamp - self.queue[0][0] >= 3600:
            _, service, latency = self.queue.popleft()
            self.latency_map[service] -= latency
            if self.latency_map[service] == 0:
                del self.latency_map[service]
    
    def get_top_services(self, timestamp: int, k: int) -> list[str]:
        if k <= 0:
            return []
        
        self._clean_expired(timestamp)
        
        if not self.latency_map:
            return []
        
        k = min(k, len(self.latency_map))
        heap = []
        
        for service, total_latency in self.latency_map.items():
            heappush(heap, (total_latency, service))
            if len(heap) > k:
                heappop(heap)
        
        return [name for _, name in heap][::-1]
    
    
# Trace Run Verification
monitor = ServiceMonitor()
monitor.log_entry(1000, "AuthService", 150)
monitor.log_entry(2000, "PaymentService", 400)
monitor.log_entry(3000, "AuthService", 350)  # Total Auth = 500

# Query inside the valid window
print(monitor.get_top_services(4000, 1))  # Output: ['AuthService']

# Query at a time where second 1000 has expired out (Auth drops to 350)
print(monitor.get_top_services(4601, 1))


