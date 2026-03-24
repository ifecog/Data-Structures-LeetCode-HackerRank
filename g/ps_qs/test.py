from collections import defaultdict, Counter, deque, OrderedDict
import random, heapq, math, bisect
from itertools import permutations
from sortedcontainers import SortedList
from typing import Optional
from functools import lru_cache
import math


def fullJustify(words, maxWidth):
    n = len(words)
    i = 0
    res = []
    
    while i < n:
        j = i
        line_len = 0
        
        while j < n and line_len + len(words[j]) + (j - i) <= maxWidth:
            line_len += len(words[j])
            j += 1
            
        num_words = j - i
        num_spaces = maxWidth - line_len
        
        if j == n or num_words == 1:
            line = ' '.join(words[i:j])
            line += ' ' * (len(line_len))
        else:
            avg = num_spaces // ()
            
    return res    