"""Given a string s, rearrange the characters of s so that any two adjacent characters are not the same.

Return any possible rearrangement of s or return "" if not possible."""

from collections import Counter
import heapq

def reorganizeString(s):
    freq = Counter(s)
    max_heap = [(-count, ch) for ch, count in freq.items()]
    heapq.heapify(max_heap)
    
    result = []
    previous = (0, '') # waiting to be pushed back
    
    while max_heap:
        count, ch = heapq.heappop(max_heap)
        result.append(ch)
        
    