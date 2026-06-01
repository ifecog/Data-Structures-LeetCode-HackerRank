"""Given a string s, partition s such that every substring of the partition is a palindrome. Return all possible palindrome partitioning of s."""

def partition(s):
    res = []
    
    def is_palindrome(sub):
        return sub == sub[::-1]
    
    def backtrack(start, path):
        if start == len(s):
            res.append(path[:])
            return
        
        for end in range(start, len(s)):
            segment = s[start:end+1]
            
            if is_palindrome(segment):
                path.append(segment)
                backtrack(end + 1, path)
                path.pop()            
    
    backtrack(0, [])
    return res

s = "aab"
print(partition(s))