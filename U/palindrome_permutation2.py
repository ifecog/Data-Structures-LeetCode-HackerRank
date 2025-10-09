"""Given a string s, return all the palindromic permutations (without duplicates) of it. Return an empty list if no palindromic permutation could be form."""

from collections import Counter

def generatePalindromes(s):
    counter = Counter(s)
    mid = ''
    half = []
    
    # 1. Check for more that 1 odd-count character
    odd_count = 0
    for ch, freq in counter.items():
        if freq % 2 == 1:
            odd_count += 1
            mid = ch
            if odd_count > 1:
                return [] # Cannot form palindrome
            
    # 2. Build half part
    for ch, freq in counter.items():
        half.extend([ch] * (freq // 2))
        
    # 3. Backtrack to generate all unique permutations of half
    results = []
    used = [False] * len(half)
    half.sort() # Sort for deeuplication
    
    def backtrack(path):
        if len(path) == len(half):
            left = ''.join(path)
            full = left + mid + left[::-1]
            results.append(full)
            return
        
        for i in range(len(half)):
            if used[i]:
                continue
            if i > 0 and half[i] == half[i - 1] and not used[i - 1]:
                continue # Skip duplicates
            
            used[i] = True
            path.append(half[i])
            backtrack(path)
            path.pop()
            used[i] = False
        
    backtrack([])
    
    return results

print(generatePalindromes("aabb"))  # ['abba', 'baab']
# print(generatePalindromes("abc"))   # []
# print(generatePalindromes("aaa"))   # ['aaa']
    
    