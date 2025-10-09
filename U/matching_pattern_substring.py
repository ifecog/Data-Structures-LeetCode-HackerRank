"""You are given a string s and a pattern string p, where p contains exactly one '*' character.

The '*' in p can be replaced with any sequence of zero or more characters.

Return true if p can be made a substring of s, and false otherwise."""

def hasMatch(s, p):
    parts = p.split('*')
    prefix, suffix = parts[0], parts[1]
    
    start = 0
    while True:
        # Find prefix occurrence from start
        pos = s.find(prefix, start)
        if pos == -1:
            return False
        
        # Check suffix after prefix
        if s.find(suffix, pos + len(prefix)) != -1:
            return True
        start = pos + 1
        

s = "leetcode"
p = "ee*e"
print(hasMatch(s, p))