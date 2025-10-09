"""Given a string s, partition s such that every substring of the partition is a palindrome. Return all possible palindrome partitioning of s."""

def partition(s):
    res = []
    path = []
    
    def is_palindrome(a):
        return a == a[::-1]
    
    def backtrack(start):
        if start == len(s):
            res.append(path[:])
            return
        
        for end in range(start, len(s)):
            substring = s[start:end+1]
            
            if is_palindrome(substring):
                path.append(substring)
                backtrack(end + 1)
                path.pop()
                
    backtrack(0)
    return res


# Example usage
print(partition("aab"))
# [["a", "a", "b"], ["aa", "b"]]
