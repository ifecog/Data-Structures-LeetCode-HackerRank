from collections import defaultdict, deque, Counter, OrderedDict
from sortedcontainers import SortedList
from functools import lru_cache
import random
import bisect
import heapq
import random
import itertools
import math


def countBlackBlocks(m, n, coordinates):
    block_counts = defaultdict(int)
    
    for i, j in coordinates:
        for di in (0, -1):
            for dj in (0, -1):
                ni, nj = i + di, j + dj