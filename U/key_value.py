"""Design a time-based key-value data structure that can store multiple values for the same key at different time stamps and retrieve the key's value at a certain timestamp.

Implement the TimeMap class:

    TimeMap() Initializes the object of the data structure.
    void set(String key, String value, int timestamp) Stores the key key with the value value at the given time timestamp.
    String get(String key, int timestamp) Returns a value such that set was called previously, with timestamp_prev <= timestamp. If there are multiple such values, it returns the value associated with the largest timestamp_prev. If there are no values, it returns "".
"""

from collections import defaultdict
import bisect


class TimeMap:
    def __init__(self):
        self.key_to_timestamps = defaultdict(list)
        
    def set(self, key, value, timestamp):
        self.key_to_timestamps[key].append((timestamp, value))
        
    def get(self, key, timestamp):
        if key not in self.key_to_timestamps:
            return ''
        
        timestamps = self.key_to_timestamps[key]
        
        left, right = 0, len(timestamps) - 1
        result = ''
        
        while left <= right:
            mid = (left + right) // 2
            
            if timestamps[mid][0] <= timestamp:
                result = timestamps[mid][1]
                left = mid + 1
            else:
                right = mid - 1
        
        return result


class TimeMap2:
    def __init__(self):
        self.key_to_timestamps = defaultdict(list)
        
    def set(self, key, value, timestamp):
        self.key_to_timestamps[key].append((timestamp, value))
        
    def get(self, key, timestamp):
        if key not in self.key_to_timestamps:
            return ''
        
        timestamps = self.key_to_timestamps[key]
        
        idx = bisect.bisect_right(timestamps, (timestamp, chr(127))) - 1
        if idx >= 0:
            return timestamps[idx][1]
        
        return ''
    

timeMap = TimeMap2()
timeMap.set("foo", "bar", 1)
print(timeMap.get("foo", 1))  # "bar"
print(timeMap.get("foo", 3))  # "bar"
timeMap.set("foo", "bar2", 4)
print(timeMap.get("foo", 4))  # "bar2"
print(timeMap.get("foo", 5))