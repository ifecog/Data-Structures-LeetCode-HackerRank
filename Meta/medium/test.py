from collections import Counter, defaultdict, deque, OrderedDict
from functools import lru_cache
import bisect, random, math, heapq, ipaddress
from sortedcontainers import SortedList
from typing import Optional








class SparseVector2:
    def __init__(self, nums):
        self.data = [(i, v) for i, v in enumerate(nums) if v != 0]
        self.idx = [i for i, _ in self.data]
        
    def dotProduct(self, dense: 'SparseVector2') -> int:
        total = 0

        for i, v in self.data:
            total += v * dense[i]
            
        return total


class SparseVector:
    def __init__(self, nums: list[int]):
        self.data = []
        for i, v in enumerate(nums):
            if v != 0:
                self.data.append((i, v))

    def dotProduct(self, vec: 'SparseVector') -> int:
        i = j = 0
        A, B = self.data, vec.data
        total = 0
        
        while i < len(A) and j < len(B):
            ia, va = A[i]
            ib, vb = B[j]
            
            if ia == ib:
                total += va * vb
                i += 1
                j += 1
            elif ia < ib:
                i += 1
            else:
                j += 1
        
        return total