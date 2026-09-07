import math
import random
import threading
import unittest
from bisect import bisect_left, bisect_right, insort
from collections import Counter, OrderedDict, defaultdict, deque
from functools import cache, lru_cache
from heapq import heapify, heappop, heappush
from itertools import permutations
from typing import List, Optional


MOD = 10**9 + 7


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
            return
        tail_node = self.tail.prev
        self.remove_node(tail_node)
        return tail_node


class LFUCache:
    def __init__(self, capacity: int):
        self.capacity = {}
        self.size = 0
        self.min_freq = 0
        self.key_map = {} # key -> node
        self.freq_map = defaultdict(DLL) # -> freq -> dll
        
    def _update(self, node):
        freq = node.freq
        self.freq_map[freq].remove_node(node)
        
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
                tail_node = self.freq_map[self.min_freq].pop_tail
                del self.key_map[tail_node.key]
                self.size -= 1
            
            new_node = Node(key, value)
            self.key_map[key] = new_node
            self.freq_map[1].add_node(new_node)
            self.min_freq = 1
            self.size += 1