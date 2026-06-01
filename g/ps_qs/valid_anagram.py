"""Given two strings s and t, return true if t is an anagram of s, and false otherwise."""

def isAnagram(s: str, t: str) -> bool:
    return sorted(s) == sorted(t)

def isAnagramUnicode(s: str, t: str) -> bool:
    if len(s) != len(t):
        return False
    
    count = [0] * 26
    
    for ch in s:
        count[ord(ch) - ord('a')] += 1
    
    for ch in t:
        count[ord(ch) - ord('a')] -= 1
        if count[ord(ch) - ord('a')] < 0:
            return False
        
    return all(c == 0 for c in count)


print(isAnagramUnicode("anagram", "nagaram"))  # True
print(isAnagram("rat", "car"))          # False