"""Design a hit counter which counts the number of hits received in the past 5 minutes (i.e., the past 300 seconds).

Your system should accept a timestamp parameter (in seconds granularity), and you may assume that calls are being made to the system in chronological order (i.e., timestamp is monotonically increasing). Several hits may arrive roughly at the same time.

Implement the HitCounter class:

HitCounter() Initializes the object of the hit counter system.
void hit(int timestamp) Records a hit that happened at timestamp (in seconds). Several hits may happen at the same timestamp.
int getHits(int timestamp) Returns the number of hits in the past 5 minutes from timestamp (i.e., the past 300 seconds)."""
from collections import deque

class HitCounter:
    def __init__(self):
        self.queue = deque() # [timestamp, hit_count_at_timestamp]
        self.total_hits = 0
    
    def hit(self, timestamp: int) -> None:
        if self.queue and self.queue[-1][0] == timestamp:
            self.queue[-1][1] += 1
        else:
            self.queue.append([timestamp, 1])
        self.total_hits += 1
    
    def getHits(self, timestamp: int) -> int:
        # Remove hits that are oldeer than 300 seconds
        while self.queue and self.queue[0][0] <= timestamp - 300:
            _, count = self.queue.popleft()
            self.total_hits -= count
        
        return self.total_hits
    
    
hitCounter = HitCounter()

hitCounter.hit(1)
hitCounter.hit(2)
hitCounter.hit(3)

print(hitCounter.getHits(4))    # 3

hitCounter.hit(300)
print(hitCounter.getHits(302))  # 4

print(hitCounter.getHits(301))  # 3
