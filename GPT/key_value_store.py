from collections import defaultdict
import bisect
import json

class TimeKVStore:
    def __init__(self):
        self.store = defaultdict(list)
        
    def set(self, key: str, value: any, timestamp: int):
        bisect.insort(self.store[key], (timestamp, value))
        # self.store[key].append((timestamp, value))
        
    def get(self, key: str, timestamp: int):
        if key not in self.store:
            return None
        
        arr = self.store[key]
        
        # Find the righmost timestamp <= query
        idx = bisect.bisect_right(arr, (timestamp, float('inf'))) - 1
        
        if idx < 0:
            return None
        
        return arr[idx][1]
    
    def serialize(self) -> str:
        # Convert timestamps + values to JSON-safe structure
        # return json.dumps(self.store)
        return json.dumps(dict(self.store)) # when using defaultdict

    @classmethod
    def deserialize(cls, data: str):
        obj = TimeKVStore()
        raw = json.loads(data)

        # JSON loads lists correctly — but tuples become lists, fix them
        for key, arr in raw.items():
            obj.store[key] = [(ts, val) for ts, val in arr]

        return obj


kv = TimeKVStore()

kv.set("a", 10, 5)
kv.set("a", 20, 10)
kv.set("a", 15, 7)
kv.set("b", "hello", 1)

print(kv.get("a", 3))   # None
print(kv.get("a", 5))   # 10
print(kv.get("a", 9))   # 15
print(kv.get("a", 20))  # 20
