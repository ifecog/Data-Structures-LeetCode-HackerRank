from collections import defaultdict, deque, Counter, OrderedDict
from sortedcontainers import SortedList
import random
import bisect
import heapq
import random
import itertools
import math
import threading
from enum import Enum


class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False
        
class Trie:
    def __init__(self):
        self.root = TrieNode()
    
    def addWord(self, word: str):
        node = self.root
        for ch in word:
            if ch not in node.children:
                node.children[ch] = TrieNode()
            node = node.children[ch]
        node.is_end = True
        
    def search(self, word: str):
        def dfs(index, node):
            if index == len(word):
                return node.is_end.
            
            ch = word[index] 
            if ch == '.':
                for child in node.children.values():
                    if dfs(index + 1, child):
                        return True
                return False
            
            else:
                if ch not in node.children:
                    return False
                return dfs(index + 1, node.children[ch])
            