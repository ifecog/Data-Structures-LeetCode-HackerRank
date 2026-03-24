"""Given two strings str1 and str2 of the same length, determine whether you can transform str1 into str2 by doing zero or more conversions.

In one conversion you can convert all occurrences of one character in str1 to any other lowercase English character.

Return true if and only if you can transform str1 into str2."""

def canConvert(str1, str2):
    if str1 == str2:
        return True
    
    mapping = {}
    
    for c1, c2 in zip(str1, str2):
        if c1 in mapping:
            if mapping[c1] != c2:
                return False
        else:
            mapping[c1] = c2
            
    return len(set(str2)) < 26
            
    