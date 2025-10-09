"""Given two strings ransomNote and magazine, return true if ransomNote can be constructed by using the letters from magazine and false otherwise.

Each letter in magazine can only be used once in ransomNote."""

from collections import defaultdict

def canConstruct(ransomeNote, magazine):
    magazine_counts = defaultdict(int)
    for char in magazine:
        magazine_counts[char] += 1
    
    for char in ransomeNote:
        if magazine_counts[char] <= 0:
            return False
        magazine_counts[char] -= 1
        
    return True

# Example usage
ransomNote = "aa"
magazine = "aab"
print(canConstruct(ransomNote, magazine))