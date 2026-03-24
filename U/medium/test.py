from collections import Counter, defaultdict, deque, OrderedDict
from functools import lru_cache
import bisect, random, math, heapq, ipaddress, itertools
from sortedcontainers import SortedList
from typing import Optional


def mostVisitedPattern(username, timestamp, website):
    data = sorted(zip(timestamp, username, website))
    
    user_history = defaultdict(list)
    for time, user, site in data:
        user_history[user].append(site)
    
    sequence_count = defaultdict(set)
    for user, sites in user_history.items():
        sequences = set(itertools.combinations(sites, 3))
        for seq in sequences:
            sequence_count[seq].add(user)
    
    max_count = 0
    res = tuple()
    for seq, users in sequence_count.items():
        count = len(users)
        if count > max_count or (count == max_count and seq < res):
            max_count = count
            res = seq
    
    return list(res)

username = ["joe","joe","joe","james","james","james","james","mary","mary","mary"]
timestamp = [1,2,3,4,5,6,7,8,9,10]
website = ["home","about","career","home","cart","maps","home","home","about","career"]

print(mostVisitedPattern(username, timestamp, website))

class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [1] * n
        self.components = n
        
    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]
    
    def union(self, x, y):
        px, py = self.find(x), self.find(y)
        if px == py:
            return False
        
        if self.rank[px] < self.rank[py]:
            self.parent[px] = py
        elif self.rank[px] > self.rank[py]:
            self.parent[py] = px
        else:
            self.parent[py] = px
            self.rank[px] += 1
        
        self.components -= 1
        return True
    
def earliestAxq(logs, n):
    logs.sort()
    uf = UnionFind(n)
    
    for time, a, b in logs:
        if uf.union(a, b):
            if uf.components == 1:
                return time
    
    return -1


def accountsMerge(accounts: list[list[str]]):
    parent = {}
    
    def find(x):
        if parent[x] != x:
            parent[x] = find(parent[x])
        return parent[x]
    
    def union(x, y):
        px, py = find(x), find(y)
        if px != py:
            parent[py] = px

    email_to_name = {}
    
    for acc in accounts:
        name = acc[0]
        first_email = acc[1]
        
        for email in acc[1:]:
            if email not in parent:
                parent[email] = email
            email_to_name[email] = name
            union(first_email, email)
    
    groups = defaultdict(list)
    for email in parent:
        root = find(email)
        groups[root].append(email)
    
    res = []
    for root, emails in groups.items():
        name = email_to_name[root]
        res.append([name] + sorted(emails))
    
    return res
    
    

def finalPrices(prices):
    stack = []
    res = prices[:]
    
    for i in range(len(prices)):
        while stack and prices[i] <= prices[stack[-1]]:
            idx = stack.pop()
            res[idx] -= prices[i]
        
        stack.append(i)
    
    return res


def isPower4(n):
    if n <= 0:
        return False
    
    while n % 4 == 0:
        n //= 4
    
    return n == 1


def isPower3(n):
    if n <= 0:
        return False
    
    while n % 3 == 0:
        n //= 3
        
    return n == 1


def judgePoint24(cards):
    EPS = 1e-6
    
    def solve(nums) -> bool:
        if len(nums) == 1:
            return abs(nums[0] - 24) > EPS
        
        n = len(nums)
        
        for i in range(n):
            for j in range(n):
                if i == j:
                    continue
                
                rest = [nums[k] for k in range(len(nums)) if k not in (i, j)]
                
                for op in ['+', '-', '*', '/']:
                    if op == '/' and nums[j] == 0:
                        continue
                    
                    if op == '+':
                        val = nums[i] + nums[j]
                    elif op == '-':
                        val = nums[i] - nums[j]
                    elif op == '*':
                        val = nums[i] * nums[j]
                    elif op == '/':
                        val = nums[i] / nums[j]
                    
                    if solve(rest + [val]):
                        return True
        
        return False
                
    
    for perm in itertools.permutations(cards):
        if solve([float(x) for x in perm]):
            return True
    
    return False



class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
        
        
def findSecondMinimumValue(root: Optional[TreeNode]):
    if not root:
        return -1
    if not root.left and not root.right:
        return -1
    
    left_val = root.left.val
    right_val = root.right.val
    
    if left_val == root.val:
        left_val = findSecondMinimumValue(root.left)
    if right_val == root.val:
        right_val = findSecondMinimumValue(root.right)
    
    if left_val != -1 and right_val != -1:
        return min(left_val, right_val)
    
    return max(left_val, right_val)



class HitCounter:
    def __init__(self):
        self.queue = deque()
        self.total_hits = 0
        
    def hit(self, timestamp):
        while self.queue and self.queue[-1][0] == timestamp:
            self.queue[-1][1] += 1
        else:
            self.queue.append([timestamp, 1])
        self.total_hits += 1


class Node:
    def __init__(self, val=0):
        self.val = val
        self.prev = None
        self.next = None
        
class FirstUnique:
    def __init__(self, nums: list[int]):
        self.count = {}          # value -> frequency
        self.nodes = {}          # value -> node (if unique)
        
        self.head = Node()
        self.tail = Node()
        self.head.next = self.tail
        self.tail.prev = self.head
        
        for num in nums:
            self.add(num)
        
    def _add_node(self, node):
        # Append to tail
        node.prev = self.tail.prev
        node.next = self.tail
        self.tail.prev.next = node
        self.tail.prev = node
        
    def _remove_node(self, node):
        # Remove from list
        prev_node = node.prev
        next_node = node.next
        prev_node.next = next_node
        next_node.prev = prev_node
    
    def showFirstUnique(self):
        if self.head.next == self.tail:
            return -1
        return self.head.next.val
    
    def add(self, value):
        if value not in self.count:
            self.count[value] = 1
            node = Node(value)
            self.nodes[value] = node
            self._add_node(node)
        else:
            self.count[value] += 1
            if self.count[value] == 2:
                node = self.nodes.pop(value, None)
                if node:
                    self._remove_node(node)
    