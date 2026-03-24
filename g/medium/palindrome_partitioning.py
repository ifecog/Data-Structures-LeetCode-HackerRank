"""Given a string s, partition s such that every substring of the partition is a palindrome. Return all possible palindrome partitioning of s."""

def partition(s: str) -> list[list[str]]:
    res = []
    
    def backtrack(start, path):
        if start == len(s):
            res.append(path[:])
            return
        
        for i in range(start, len(s)):
            substr = s[start:i+1]
            
            if substr == substr[::-1]:
                path.append(substr)
                backtrack(i + 1, path)
                path.pop()
    
    backtrack(0, [])
    return res
    
s = "aab"
print(partition(s))