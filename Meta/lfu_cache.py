"""Design and implement a data structure for a Least Frequently Used (LFU) cache.

Implement the LFUCache class:

LFUCache(int capacity) Initializes the object with the capacity of the data structure.
int get(int key) Gets the value of the key if the key exists in the cache. Otherwise, returns -1.
void put(int key, int value) Update the value of the key if present, or inserts the key if not already present. When the cache reaches its capacity, it should invalidate and remove the least frequently used key before inserting a new item. For this problem, when there is a tie (i.e., two or more keys with the same frequency), the least recently used key would be invalidated.
To determine the least frequently used key, a use counter is maintained for each key in the cache. The key with the smallest use counter is the least frequently used key.

When a key is first inserted into the cache, its use counter is set to 1 (due to the put operation). The use counter for a key in the cache is incremented either a get or put operation is called on it.

The functions get and put must each run in O(1) average time complexity."""

import threading
from collections import defaultdict


class Node:
    def __init__(self, key=0, val=0):
        self.key = key
        self.val = val
        self.freq = 1
        self.prev = self.next = None
        

class DLL:
    def __init__(self):
        self.head = Node()
        self.tail = Node()
        self.head.next = self.tail
        self.tail.prev = self.head
        self.size = 0
    
    def add_node(self, node):
        node.prev = self.head
        node.next = self.head.next
        self.head.next.prev = node
        self.head.next = node
        self.size += 1
    
    def remove_node(self, node):
        prev_node, next_node = node.prev, node.next
        prev_node.next = next_node
        next_node.prev = prev_node
        self.size -= 1
        
    def pop_tail(self):
        if self.size == 0:
            return None
        tail_node = self.tail.prev
        self.remove_node(tail_node)
        return tail_node
    

class LFUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.size = 0
        self.min_freq = 0
        self.key_map = {} # key -> node
        self.freq_map = defaultdict(DLL) # freq -> dll
        
    def _update(self, node):
        """Promote a node from freq f to freq f + 1"""
        freq = node.freq
        self.freq_map[freq].remove_node(node)
        
        # If this was the only node at min_freq, min_freq goes up
        if self.min_freq == freq and self.freq_map[freq].size == 0:
            self.min_freq += 1
            
        node.freq += 1
        self.freq_map[node.freq].add_node(node)
        
    def get(self, key: int) -> int:
        if key not in self.key_map:
            return -1
        node = self.key_map.get(key)
        self._update(node)
        return node.val
    
    def put(self, key: int, value: int) -> None:
        if self.capacity == 0:
            return
        
        if key in self.key_map:
            node = self.key_map.get(key)
            node.val = value
            self._update(node)
        else:
            if self.size == self.capacity:
                tail = self.freq_map[self.min_freq].pop_tail()
                del self.key_map[tail.key]
                self.size -= 1
                
            new_node = Node(key, value)
            self.key_map[key] = new_node
            self.freq_map[1].add_node(new_node)
            self.min_freq = 1
            self.size += 1
                

# Normal case
lfu = LFUCache(2)
lfu.put(1, 1)   # freq[1]: [1]
lfu.put(2, 2)   # freq[1]: [2,1]
lfu.get(1)      # → 1, freq[1]:[2], freq[2]:[1], min=1
lfu.put(3, 3)   # evict 2 (LRU at min_freq=1), freq[1]:[3], freq[2]:[1]
lfu.get(2)      # → -1 (evicted)
lfu.get(3)      # → 3, freq[2]:[3,1], min=2
lfu.get(1)      # → 1, freq[2]:[3], freq[3]:[1]

# Edge: capacity 1
lfu = LFUCache(1)
lfu.put(1, 1)
lfu.put(2, 2)   # evicts 1
lfu.get(1)      # → -1
lfu.get(2)      # → 2

# Edge: update existing key
lfu = LFUCache(2)
lfu.put(1, 1)
lfu.put(1, 10)  # update, no eviction
lfu.get(1)      # → 10

"""I can prevent race conditions by locking critical parts of the code so that multiple threads are not attempting to access the same parts of the code at once. I'll use a thrading.Lock() and wrap the functionalities of the get and put methods under this lock."""