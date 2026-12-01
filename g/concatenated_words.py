"""Given an array of strings words (without duplicates), return all the concatenated words in the given list of words.

A concatenated word is defined as a string that is comprised entirely of at least two shorter words (not necessarily distinct) in the given array."""

from functools import lru_cache


def findAllConcatenatedWordsInADict(words: list[str]) -> list[str]:
    if not words:
        return []
    
    word_set = set(words)
    res = []
    
    @lru_cache(None)
    def can_form(word: str) -> bool:
        # Try every split point
        for i in range(1, len(word)):
            prefix = word[:i]
            suffix = word[i:]
            
            if prefix in word_set:
                if suffix in word_set:
                    return True
            
                # Or suffix can be broken further
                if can_form(suffix):
                    return True
            
        return False
    
    for word in words:
        # Prevent using itself
        word_set.remove(word)
        
        if can_form(word):
            res.append(word)
        
        word_set.add(word)        
    
    return res


words = ["cat","dog","catdog"]
print(findAllConcatenatedWordsInADict(words))