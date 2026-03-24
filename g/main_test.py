from collections import defaultdict, Counter, deque, OrderedDict
import random, heapq, math, bisect
from itertools import permutations
from sortedcontainers import SortedList
from typing import Optional
from functools import lru_cache
import math


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
        

class Codec:
    def serialize(self, root):
        if not root:
            return ""
        
        queue = deque([root])
        res = []
        
        while queue:
            node = queue.popleft()
            
            if node:
                res.append(str(node.val))
                queue.append(node.left)
                queue.append(node.right)
            else:
                res.append("null")
        
        return ",".join(res)
    
    def deserialize(self, data):
        if not data:
            return None
        
        values = data.split(",")
        root = TreeNode(int(values[0]))
        
        queue = deque([root])
        i = 1
        
        while queue:
            node = queue.popleeft()
            
            if values[i] != "null":
                node.left = TreeNode(int(values[i]))
                queue.append(node.left)
            
            if i < len(values) and values[i] != "null":
                node.right = TreeNode(int(values[i]))
                queue.append(node.right)
            
            i += 1
        
        return root