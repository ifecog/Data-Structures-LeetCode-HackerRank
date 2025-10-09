"""
Design a hit counter which counts the number of hits received in the past 5 minutes.

Each function accepts a timestamp parameter (in seconds granularity) and you may assume that calls are being made to the system in chronological order (ie, the timestamp is monotonically increasing). You may assume that the earliest timestamp starts at 1.

It is possible that several hits arrive roughly at the same time.
"""
class HitCounter:
    def __init__(self):
        self.times = [0] * 300
        self.hits = [0] * 300
        
    def hit(self, timestamp):
        index = timestamp % 300
        if self.times[index] != timestamp:
            # The bucket is stale, reset it
            self.times[index] = timestamp
            self.hits[index] = 1
        else:
            self.hits[index] += 1
            
    def getHits(self, timestamp):
        total = 0
        for i in range(300):
            if timestamp - self.times[i] < 300:
                total += self.hits[i]
        
        return total
            
    