"""From any string, we can form a subsequence of that string by deleting some number of characters (possibly no deletions).

Given two strings source and target, return the minimum number of subsequences of source such that their concatenation equals target. If the task is impossible, return -1."""

def shortestWay(source, target):
    # First check: Can we even form target?
    source_set = set(source)
    for ch in target:
        if ch not in source_set:
            return -1  # Impossible!
        
    i = 0  # Current position in target
    count = 0  # Number of subsequences used
    
    while i < len(target):
        count += 1  # Start a new subsequence
        
        # Greedy: match as many characters as possible in one pass
        for char in source:
            if i < len(target) and char == target[i]:
                i += 1  # Found a match, move to next target char
                
    return count

# Example usage
source = "xyz"
target = "xzyxz"
print(shortestWay(source, target))        