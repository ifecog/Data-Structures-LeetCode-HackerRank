from collections import defaultdict, Counter, deque, OrderedDict
import random, heapq, math, bisect
from itertools import permutations
from sortedcontainers import SortedList
from typing import Optional
from functools import lru_cache
import math


import hashlib
from collections import defaultdict

def findDuplicate(paths: list[str]) -> list[list[str]]:
    content_map = defaultdict(list)
    
    for path in paths:
        parts = path.split(' ')
        root = parts[0]
        for file_info in parts[1:]:
            name, _ = file_info.split('(')
            full_path = f"{root}/{name}"
            
            # Hash the file instead of storing content
            file_hash = hash_file(full_path)
            content_map[file_hash].append(full_path)
    
    return [group for group in content_map.values() if len(group) > 1]

def hash_file(filepath):
    hasher = hashlib.md5()  # or sha256 for less collision
    with open(filepath, 'rb') as f:
        while chunk := f.read(8192):  # read in chunks
            hasher.update(chunk)
    return hasher.hexdigest()

paths = ["root/a 1.txt(abcd) 2.txt(efgh)","root/c 3.txt(abcd)","root/c/d 4.txt(efgh)","root 4.txt(efgh)"]
print(findDuplicate(paths))