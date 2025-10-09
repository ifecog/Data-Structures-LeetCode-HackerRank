"""Design a time-based key-value data structure that can store multiple values for the same key at different time stamps and retrieve the key's value at a certain timestamp.

Implement the TimeMap class:

    TimeMap() Initializes the object of the data structure.
    void set(String key, String value, int timestamp) Stores the key key with the value value at the given time timestamp.
    String get(String key, int timestamp) Returns a value such that set was called previously, with timestamp_prev <= timestamp. If there are multiple such values, it returns the value associated with the largest timestamp_prev. If there are no values, it returns "".
"""

from collections import defaultdict

class TimeMap:
    def __init__(self):
        # Dictionary mapping each key -> list of (timestamp, value) pairs
        # Each list is sorted by timestamp because we always append in increasing order
        self.key_to_timestamps = defaultdict(list)
    
    def set(self, key: str, value: str, timestamp: int):
        # Append (timestamp, value) for the key
        # Timestamps are guaranteed to be increasing for each key
        self.key_to_timestamps[key].append((timestamp, value))
    
    def get(self, key: str, timestamp: int):
        # If key not found, return empty string
        if key not in self.key_to_timestamps:
            return ''
        
        # Get list of (timestamp, value) for this key
        timestamps = self.key_to_timestamps[key]
        
        # Binary search boundaries
        left, right = 0, len(timestamps) - 1
        result = ''
        
        # Binary search to find the value with the largest timestamp <= given timestamp
        while left <= right:
            mid = (left + right) // 2
            
            if timestamp >= timestamps[mid][0]:
                # Candidate found: update result and try to find a later timestamp
                result = timestamps[mid][1]
                left = mid + 1
            else:
                # Too far in the future, move left
                right = mid - 1
        
        # Return the last valid result (or '' if none found)
        return result

    
timeMap = TimeMap()
timeMap.set("foo", "bar", 1)
print(timeMap.get("foo", 1))  # "bar"
print(timeMap.get("foo", 3))  # "bar"
timeMap.set("foo", "bar2", 4)
print(timeMap.get("foo", 4))  # "bar2"
print(timeMap.get("foo", 5))