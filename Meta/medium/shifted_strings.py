"""
Given a string, we can "shift" each of its letter to its successive letter, for example: "abc" -> "bcd". We can keep "shifting" which forms the sequence:

"abc" -> "bcd" -> ... -> "xyz"

Given a list of strings which contains only lowercase alphabets, group all strings that belong to the same shifting sequence.
"""

from collections import defaultdict

def groupStrings(strings):
    groups = defaultdict(list)
    
    for s in strings:
        if len(s) == 1: # single letter strings share a group
            groups[()].append(s)
            continue
        
        key = []
        for i in range(len(s) - 1):
            diff = (ord(s[i+1]) - ord(s[i])) % 26
            key.append(diff)
            
        groups[tuple(key)].append(s)
        
    # print(groups.keys())
    
    return list(groups.values())


Input = ["abc", "bcd", "acef", "xyz", "az", "ba", "a", "z"]
print(groupStrings(Input))
# Output:
# [
#   ["abc","bcd","xyz"],
#   ["az","ba"],
#   ["acef"],
#   ["a","z"]
# ]


def groupUniformShift(strings):
    groups = defaultdict(list)
    
    for s in strings:
        if len(s) == 1:
            groups[()].append(s)
            continue
    
        key = []
        base = ord(s[0]) - ord('a')
        for ch in s:
            # Subtract base, modulo 26
            diff = (ord(ch) - ord('a') - base) % 26
            key.append(diff)
    
        groups[tuple(key)].append(s)
    
    return list(groups.values())
    
strings = ["abc", "bcd", "acef", "xyz", "az", "ba", "a", "z"]
print(groupUniformShift(strings))
