import heapq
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
INF = float("inf")
DIRECTIONS = [(0, 1), (1, 0), (0, -1), (-1, 0)]


def singleNumberII(nums):
    ones = twos = 0
    
    for num in nums:
        ones = (ones ^ num) & ~twos
        twos = (twos ^ num) & ~ones
    
    return ones


def singleNumber(nums):
    single = 0
    for num in nums:
        single ^= num
    return single


def hammingWeight(n):
    count = 0
    while n:
        count += n & 1
        n >>= 1
    return count


def hamming(n):
    count = 0
    while n:
        count += n & 1
        n >>= 1
    return count
