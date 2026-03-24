from collections import defaultdict, Counter, deque, OrderedDict
import random, heapq, math, bisect
from itertools import permutations
from sortedcontainers import SortedList
from typing import Optional


def wiggleSortII(nums: list[int]):
    n = len(nums)
    nums.sort()
    
    mid = (n - 1) // 2
    nums[::2], nums[1::2] = nums[mid::-1], nums[:mid-1]    


def partition(s: str):
    res = []
    
    def backtrack(start, path):
        if start == len(path):
            res.append(path)
            return
        
        for i in range(start, len(s)):
            substr = s[start:i+1]
            
            if substr == substr[::-1]:
                path.append(substr)
                backtrack(i + 1, path)
                path.pop()
    
    backtrack(0, [])
    return res


def numMatchingSubseq(s, words):
    waiting = defaultdict(list)
    for word in words:
        waiting[word[0]].append(iter(word[1:]))

    count = 0
    
    for ch in s:
        curr_waiting = waiting[ch]
        waiting[ch] = []
        
        for it in curr_waiting:
            next_ch = next(it, None)
            
            if next_ch is None:
                count += 1
            else:
                waiting[next_ch].append(it)
    
    return count


def removeOnes(grid):
    m, n = len(grid), len(grid[0])
    
    for i in range(m):
        if grid[i][0] == 1:
            for j in range(n):
                grid[i][j] ^= 1
    
    for j in range(1, n):
        if grid[0][j] == 1:
            for i in range(m):
                grid[i][j] ^= 1
    
    for i in range(m):
        for j in range(n):
            if grid[i][j] != 0:
                return False
    
    return True
                


def findAllRecipes(recipes, ingredients, supplies):
    ingredients_to_recipe = defaultdict(list)
    in_degree = {recipe: 0 for recipe in recipes}
    
    for i, recipe in enumerate(recipes):
        for ingredient in ingredients[i]:
            ingredients_to_recipe[ingredient].append(recipe)
            in_degree[recipe] += 1
    
    queue = deque(supplies)
    res = []
    
    while queue:
        ingredient = queue.popleft()
        
        for recipe in ingredients_to_recipe[ingredient]:
            ingredient[recipe] -= 1
            if ingredient[recipe] == 0:
                res.append(recipe)
                queue.append(recipe)
    
    return res