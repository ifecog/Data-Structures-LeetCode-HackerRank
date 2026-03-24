"""You are given two strings order and s. All the characters of order are unique and were sorted in some custom order previously.

Permute the characters of s so that they match the order that order was sorted. More specifically, if a character x occurs before a character y in order, then x should occur before y in the permuted string.

Return any permutation of s that satisfies this property."""
from collections import Counter

def customSortString(order, s):
    count = Counter(s)
    res = []
    
    # Add characters in the order defined
    for ch in order:
        if ch in count:
            res.append(ch * count[ch])
            del count[ch]
        
    # Add remaining characters
    for ch, freq in count.items():
        res.append(ch * freq)
        
    return ''.join(res)

order = "cba"
s = "abcd"
print(customSortString(order, s))