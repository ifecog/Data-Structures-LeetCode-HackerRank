from collections import Counter, defaultdict, deque, OrderedDict
from functools import lru_cache
import bisect, random, math, heapq, ipaddress


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
        

def maxPathSum(root):
    max_sum = float('-inf')
    
    def dfs(node):
        nonlocal max_sum
        
        if not node:
            return 0
        
        left_gain = max(dfs(node.left), 0)
        right_gain = max(dfs(node.right), 0)
        
        curr_path_sum = node.val + left_gain + right_gain
        
        max_sum = max(max_sum, curr_path_sum)
        
        return node.val + max(left_gain, right_gain)
    
    dfs(root)
    return max_sum

        
def minCameraCover(root):
    cameras = 0
    
    def dfs(node):
        nonlocal cameras
        
        if not node:
            return 2
        
        left, right = dfs(node.left), dfs(node.right)
        
        if left == 0 or right == 0:
            cameras += 1
            return 1
        
        if left == 1 or right == 1:
            return 2
        
        return 0
    
    root_state = dfs(root)
    if root_state == 0:
        cameras += 1
    
    return cameras