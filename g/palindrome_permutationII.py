"""Given a string s, return all the palindromic permutations (without duplicates) of it. Return an empty list if no palindromic permutation could be form."""

from collections import Counter

def generatePalindromes(s: str) -> list[str]:
    # Step 1: Check if palindrome is possible
    freq = Counter(s)
    odd_chars = [ch for ch, count in freq.items() if count % 2 == 1]
    
    if len(odd_chars) > 1:
        return []
    
    # Step 2: Build the half string and middle character
    half = []
    middle = odd_chars[0] if odd_chars else ""
    
    for ch, count in freq.items():
        half.extend([ch] * (count // 2))
    
    # Step 3: Generate all unique permutations of half
    used = [False] * len(half)
    result = []
    
    def backtrack(path: list[str]):
        if len(path) == len(half):
            # Step 4: Mirror to form palindrome
            palindrome = "".join(path) + middle + "".join(reversed(path))
            result.append(palindrome)
            return
        
        for i in range(len(half)):
            if used[i]:
                continue
            
            # Skip duplicates: if same char at same position, skip
            if i > 0 and half[i] == half[i-1] and not used[i-1]:
                continue
            
            used[i] = True
            path.append(half[i])
            backtrack(path)
            path.pop()
            used[i] = False
    
    backtrack([])
    return result

print(generatePalindromes("aabb"))  # ['abba', 'baab']