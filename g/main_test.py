from collections import defaultdict, Counter, deque, OrderedDict
import random, math, bisect
from itertools import permutations
from sortedcontainers import SortedList
from typing import Optional
from functools import lru_cache
import math
import threading
from heapq import heapify, heappop, heappush


from typing import Optional
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
        

def pathSum(root: Optional[TreeNode], targetSum: int) -> list[list[int]]:
    if not root:
        return 0
    
    prefix_map = defaultdict(int) # prefix_sum -> freq
    prefix_map[0] = 1 # base case: sum 0 has 1 way
    
    def dfs(node, curr_sum):
        if not node:
            return 0
        
        curr_sum += node.val
        
        count = prefix_map[curr_sum - targetSum]
        
        prefix_map[curr_sum] += 1
        
        count += dfs(node.left, curr_sum)
        count += dfs(node.right, curr_sum)
        
        prefix_map[curr_sum] -= 1
        
        return count
    
    return dfs(root, 0)
        

def hasPathSum(root: Optional[TreeNode], targetSum: int) -> bool:
    if not root:
        return False
    
    queue = deque([(root, root.val)])
    
    while queue:
        node, curr_sum = queue.popleft()
        
        if not node.left and node.right:
            if curr_sum ==  targetSum:
                return True
        
        if node.left:
            queue.append((node.left, curr_sum + node.left.val))
        if node.right:
            queue.append((node.right, curr_sum + node.right.val))
    
    return False
        

def maxPathSum(root: Optional[TreeNode]):
    max_sum = float("-inf")
    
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

        
def rob(root: Optional[TreeNode]):
    def helper(node):
        if not node:
            return 0
        
        rob_root = node.val
        if node.left:
            rob_root += helper(node.left.left) + helper(node.left.right)
        if node.right:
            rob_root += helper(node.right.left) + helper(node.right.right)
        
        rob_children = helper(node.left) + helper(node.right)
        return max(rob_root, rob_children)
    
    return helper(root)    

root = TreeNode(3)
root.left = TreeNode(4)
root.right = TreeNode(5)
root.left.left = TreeNode(1)
root.left.right = TreeNode(3)
root.right.right = TreeNode(1)

print(rob(root))
    
class LFUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.size = 0
        self.min_freq = 0
        self.key_map = {} # key -> node
        self.freq_map = defaultdict(DLL) # freq -> dll
        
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
                tail = self.freq_map[self.min_freq].pop_tail()
                del self.key_map[tail.key]
                self.size -= 1
        
            new_node = Node(key, value)
            self.key_map[key] = new_node
            self.freq_map[1].add_node(new_node)
            self.min_freq = 1
            self.size += 1


# class Node:
#     def __init__(self, key=0, val=0):
#         self.key = key
#         self.val = val
#         self.prev = self.next = None
    

# class DLL:
#     def __init__(self):
#         self.head = Node()
#         self.tail = Node()
#         self.head.next = self.tail
#         self.tail.prev = self.head
        
#     def _add_node(self, node):
#         node.prev = self.head
#         node.next = self.head.next
#         self.head.next.prev = node
#         self.head.next = node
    
#     def _remove_node(self, node):
#         prev_node, next_node = node.prev, node.next
#         prev_node.next = next_node
#         next_node.prev = prev_node
    
#     def _move_to_head(self, node):
#         self._remove_node(node)
#         self._add_node(node)
    
#     def _pop_tail(self):
#         tail_node = self.tail.prev
#         self._remove_node(tail_node)
#         return tail_node
    

# class LRUCache:
#     def __init__(self, capacity: int):
#         self.capacity = capacity
#         self.cache = {}
#         self.dll = DLL()
#         self.lock = threading.Lock()
    
#     def get(self, key: int) -> int:
#         with self.lock:
#             node = self.cache.get(key)
#             if not node:
#                 return -1
            
#             self.dll._move_to_head(node)
#             return node.val
    
#     def put(self, key: int, value: int) -> None:
#         with self.lock:
#             node = self.cache.get(key)
            
#             if not node:
#                 new_node = Node(key, value)
                
#                 if len(self.cache) >= self.capacity:
#                     tail = self.dll._pop_tail()
#                     del self.cache[tail.key]
                
#                 self.cache[key] = new_node
#                 self.dll._add_node(new_node)
                
#             else:
#                 node.value = value
#                 self.dll._move_to_head(node)
            

# # Example usage
# lru = LRUCache(2)
# lru.put(1, 1)
# lru.put(2, 2)
# print(lru.get(1))  # returns 1
# lru.put(3, 3)      # evicts key 2
# print(lru.get(2))  # returns -1 (not found)
# lru.put(4, 4)      # evicts key 1
# print(lru.get(1))  # returns -1 (not found)
# print(lru.get(3))  # returns 3
# print(lru.get(4))  # returns 4


# class TrieNode:
#     def __init__(self):
#         self.children = {}
#         self.weight = -1
        

# class WordFilter:
#     def __init__(self, words: list[str]):
#         self.root = TrieNode()
        
#         for weight, word in enumerate(words):
#             combined = word + '{' + word
#             n = len(word)
            
#             for i in range(n + 1):
#                 node = self.root
                
#                 for ch in combined[i:]:
#                     if ch not in node.children:
#                         node.children[ch] = TrieNode()
#                     node = node.children[ch]
#                     node.weight = weight
                    
#     def f(self, pref: str, suff: str) -> int:
#         search = suff + "{" + pref
#         node = self.root
        
#         for ch in search:
#             if ch not in node.children:
#                 return -1
#             node = node.children[ch]
        
#         return node.weight


# def generatePalindromes(s: str) -> list[str]:
#     freq = Counter(s)
    
#     odd_chars = [ch for ch, count in freq.items() if count % 2 == 1]
#     if len(odd_chars) > 1:
#         return []
    
#     half = []
#     middle = odd_chars[0] if odd_chars else ""
    
#     for ch, count in freq.items():
#         half.extend([ch] * (count // 2))
    
#     used = [False] * len(half)
#     res = []
    
#     def backtrack(path): # O((n//2)! * n) time
#         if len(path) == len(half):
#             palindrome = "".join(path) + middle + "".join(reversed(path))
#             res.append(palindrome)
#             return
        
#         for i in range(len(half)):
#             if used[i]:
#                 continue
#             if i > 0 and half[i] == half[i - 1] and not used[i - 1]:
#                 continue
            
#             used[i] = True
#             path.append(half[i])
#             backtrack(path)
#             path.pop()
#             used[i] = False
            
#     backtrack([])
#     return res
    
# print(generatePalindromes("aabb"))  # ['abba', 'baab']