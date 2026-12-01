"""Design a data structure for a temperature monitoring system that supports real-time temperature data insertion and efficient querying of data from the last N days.

Interfaces that need to be implemented:

insert(temperature)Insert a new temperature reading.
get_moving_average(): Returns the moving average of the most recent N temperature readings.
get_max_temp()Return the maximum value among the most recent N temperature readings, with a time complexity of O(1)."""

from collections import deque


class TemperatureMonitor:
    def __init__(self, n):
        self.n = n
        self.queue = deque()
        self.total = 0
        self.max_deque = deque()
        
    def insert(self, temperature: int):
        self.queue.append(temperature)
        self.total += temperature
        
        while self.max_deque and self.max_deque[-1] <= temperature:
            self.max_deque.pop()
        self.max_deque.append(temperature)
        
        if len(self.queue) > self.n:
            to_remove = self.queue.popleft()
            self.total -= to_remove
            
            if self.max_deque[0] == to_remove:
                self.max_deque.popleft()
    
    def get_moving_average(self):
        if not self.queue:
            return 0
        return self.total / len(self.queue)
    
    def get_max_temp(self):
        if not self.queue:
            return 0
        return self.max_deque[0]
    
monitor = TemperatureMonitor(3)
monitor.insert(10)
monitor.insert(20)
monitor.insert(15)
print(monitor.get_moving_average())
# 15.0
print(monitor.get_max_temp())
# 20
monitor.insert(25)