from collections import defaultdict, deque, Counter, OrderedDict
from sortedcontainers import SortedList
from functools import lru_cache
import random
import bisect
import heapq
import random
from itertools import permutations, combinations
import math


def mostVisitedPattern(username, timestamp, website):
    data = sorted(zip(timestamp, username, website))
    
    user_history = defaultdict(list)
    for _, user, site in data:
        user_history[user].append(site)
    
    sequence_count = defaultdict(set)
    for user, sites in user_history.items():
        sequences = set(combinations(sites, 3))
        for seq in sequences:
            sequence_count[seq].add(user)
    
    max_count = 0
    result = tuple()
    for seq, users in sequence_count.items():
        count = len(users)
        
        if count > max_count or (count == max_count and seq < result):
            max_count = count
            result = seq
            
    return list(result)