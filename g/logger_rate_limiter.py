"""Design a logger system that receives a stream of messages along with their timestamps. Each unique message should only be printed at most every 10 seconds (i.e. a message printed at timestamp t will prevent other identical messages from being printed until timestamp t + 10).

All messages will come in chronological order. Several messages may arrive at the same timestamp.

Implement the Logger class:

Logger() Initializes the logger object.
bool shouldPrintMessage(int timestamp, string message) Returns true if the message should be printed in the given timestamp, otherwise returns false."""


class Logger:
    def __init__(self):
        self.last_time = {} # message -> timestamp
        
    def shouldPrintMessage(self, timestamp: int, message: str) -> bool:
        if message not in self.last_time:
            self.last_time[message] = timestamp
            return True
        
        if timestamp - self.last_time[message] >= 10:
            self.time[message] = timestamp
            return True
        
        return False
    
    
"""Now, suppose the system experiences occasional processing delays that cause messages to “queue up” within the 10-second window. Because of this delay, several messages might arrive all at once after being held back for a short period.

The new requirement is:
If, within that delayed batch of messages, none of them were printed in the previous 10 seconds, then all of them should be allowed to be processed (printed).
In other words, even though the timestamps fall close together due to delay, the logger should still permit them, since they were originally generated outside the restricted 10-second window but only arrived later due to system lag."""

from collections import defaultdict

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
            # Sort by event time
            entries.sort()
            
            earliest_time = entries[0][0]
            latest_time = entries[-1][0]
            
            last_time = self.last_printed.get(msg, float('-inf'))
            
            # Event-time based check
            if earliest_time - last_time >= 10:
                # Allow all messages in this batch for this msg
                for _, idx in entries:
                    res[idx] = True
                    
                # Update using latest event-time
                self.last_printed[msg] = latest_time
        
        return res
    
logger = Logger2()

batch = [
    (100, "foo"),
    (101, "foo"),
    (102, "foo")
]

print(logger.shouldPrintBatch(batch))
