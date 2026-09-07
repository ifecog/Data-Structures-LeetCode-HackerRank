"""A subsequence of a string is a new string that is formed from the original string by deleting some (can be none) of the characters without disturbing the relative positions of the remaining characters. (i.e., "ace" is a subsequence of "abcde" while "aec" is not).

Given two strings source and target, return the minimum number of subsequences of source such that their concatenation equals target. If the task is impossible, return -1."""

def shortestWay(source: str, target: str) -> int:
    if not source:
        return -1
    if not target:
        return 0
    
    m, n = len(source), len(target)
    num_subseq = 0
    
    t_index = 0
    while t_index < n:
        t_index_start = t_index
        
        s_index = 0
        # Greedy pass through souroce to match target
        while s_index < m and t_index < n:
            if source[s_index] == target[t_index]:
                t_index += 1
            s_index += 1
            
        # If the target pointer did not move, character is absent
        if t_index == t_index_start:
            return -1
        
        num_subseq += 1
    
    return num_subseq


source = "abc"
target = "abcbc"
print(shortestWay(source, target))