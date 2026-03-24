"""A string is “contained” if all occurrences of any character appear contiguously (in one block).

Examples:

✅ "GGGYYY" → contained

❌ "GYGY" → not contained

✅ "AABBBCC" → contained

❌ "ABAC" → not contained

Task

You are given:

A stream (string) of characters

An integer k (partition size)

Steps:

Divide the stream into substrings of size k (last chunk may be smaller).

For each substring, determine whether it is contained.

Return the count of contained substrings (or optionally a list — I’ll show both)."""

def countContainedSubstrings(stream: str, k: int) -> int:
    def is_contained(s):
        seen = set()
        prev = None
        
        for ch in s:
            if ch != prev and ch in seen:
                return False
            
            seen.add(ch)
            prev = ch
        
        return True
    
    count = 0
    
    # Partition the string into chunks of k
    for i in range(0, len(stream), k):
        chunk = stream[i:i+k]
        if is_contained(chunk):
            count += 1
    
    return count


class Alert:
    def __init__(self, alert_type: str, priority: int, timestamp: int):
        self.alert_type = alert_type
        self.priority = priority
        self.last_seen = timestamp
        self.buffer = []
        
    def _dispatch(self, alert):
        