"""Design a logger system that receives a stream of messages along with their timestamps. Each unique message should only be printed at most every 10 seconds (i.e. a message printed at timestamp t will prevent other identical messages from being printed until timestamp t + 10).

All messages will come in chronological order. Several messages may arrive at the same timestamp.

Implement the Logger class:

Logger() Initializes the logger object.
bool shouldPrintMessage(int timestamp, string message) Returns true if the message should be printed in the given timestamp, otherwise returns false."""

from collections import defaultdict, deque


class Logger:
    def __init__(self):
        self.last_time = {} # message -> timestamp
        
    def shouldPrintMessage(self, timestamp: int, message: str) -> bool:
        if message not in self.last_time:
            self.last_time[message] = timestamp
            return True
        
        if timestamp - self.last_time[message] >= 10:
            self.last_time[message] = timestamp
            return True
        
        return False
    
"""Design a rate limitor that limits requests to K times for every 30 seconds.

It's very similar to https://leetcode.com/problems/logger-rate-limiter/ but with a K value."""

class Logger:
    def __init__(self, rate: int, limit: int):
        self.rate = rate
        self.limit = limit
        self.data = {} # messge -> deque of timestamps
        
    def shouldPrintMessage(self, timestamp: int, message: str) -> bool:
        if message not in self.data:
            self.data[message] = deque([timestamp])
            return True
        
        timestamps = self.data[message]
        
        # Remove timestamps that are outside of the time window
        while timestamps and timestamps[0] <= timestamp - self.limit:
            timestamps.popleft()
            
        if len(timestamps) >= self.rate:
            return False
        
        timestamps.append(timestamp)
        return True
    
    
"""Now, suppose the system experiences occasional processing delays that cause messages to “queue up” within the 10-second window. Because of this delay, several messages might arrive all at once after being held back for a short period.

The new requirement is:
If, within that delayed batch of messages, none of them were printed in the previous 10 seconds, then all of them should be allowed to be processed (printed).
In other words, even though the timestamps fall close together due to delay, the logger should still permit them, since they were originally generated outside the restricted 10-second window but only arrived later due to system lag."""

class Logger2:
    def __init__(self):
        self.last_printed = {} # message -> last printed event time
        
    def shouldPrintBatch(self, batch: list[tuple[int, str]]) -> list[bool]:
        # Group messages by content
        groups = defaultdict(list)
        for idx, (ts, msg) in enumerate(batch):
            groups[msg].append((ts, idx))
        
        res = [False] * len(batch)
        
        for msg, entries in groups.items():
            entries.sort() # Ensure chronological order
            
            last_ts = self.last_printed.get(msg, float('-inf'))
            earliest_in_batch = entries[0][0]

            # The "Grace Period" Check:
            # If the first message in this delayed batch is valid...
            if earliest_in_batch - last_ts >= 10:
                # ...then the requirement says "ALL of them should be allowed"
                for _, idx in entries:
                    res[idx] = True
                
                # Update the threshold to the LATEST timestamp in the batch
                self.last_printed[msg] = entries[-1][0]
            else:
                # If the earliest was too soon, we fall back to 
                # standard one-by-one processing for the rest of the batch
                curr_last = last_ts
                for ts, idx in entries:
                    if ts - curr_last >= 10:
                        res[idx] = True
                        curr_last = ts
                self.last_printed[msg] = curr_last
        
        return res
    
logger = Logger2()

batch = [
    (100, "foo"),
    (101, "foo"),
    (102, "foo")
]

print(logger.shouldPrintBatch(batch))
