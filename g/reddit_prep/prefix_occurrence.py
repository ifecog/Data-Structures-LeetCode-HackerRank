"""You are given an undirected graph tree where each node corresponds to a letter. You are also given a string. Find the number of occurrences of every prefix in the given string inside the undirected graph"""

from collections import defaultdict


def build_lps(s):
    n = len(s)
    lps = [0] * n
    j = 0
    
    for i in range(1, n):
        while j > 0 and s[i] != s[j]:
            j = lps[j-1]
        
        if s[i] == s[j]:
            j += 1
        lps[i] = j
    
    return lps

def count_prefix_occurrences(n, edges, labels, s):
    graph = defaultdict(list)
    for u, v in edges:
        graph[u].append(v)
        graph[v].append(u)
        
    lps = build_lps(s)
    res = [0] * len(s)
    
    def dfs(node, parent, matched_len):
        # KMP state transition for the current node's label
        while matched_len > 0 and labels[node] != s[matched_len]:
            matched_len = lps[matched_len - 1]
            
        if labels[node] == s[matched_len]:
            matched_len += 1
        
        # If we have any match, increment the result for this specific prefix length
        if matched_len > 0:
            res[matched_len - 1] += 1
        
        # Explore neighbors
        for neigh in graph[node]:
            if neigh != parent:
                # We only continue if the path could still potentially match the string
                # or if we are using full KMP substring search logic.
                dfs(neigh, node, matched_len)
    
    # To find all occurrences in an undirected tree, we must consider 
    # every node as a potential starting point for a prefix.
    for i in range(n):
        # We start with matched_len = 0 for each new starting node
        dfs(i, -1, 0)
        
    # Standard KMP post-processing: 
    # A match of length k also counts as a match for its longest prefix-suffix.
    for i in range(len(s) - 1, 0, -1):
        if lps[i] > 0:
            res[lps[i] - 1] += res[i]
            
    return res
    

n = 4
edges = [
    (0, 1),
    (0, 2),
    (1, 3)
]
labels = ['a', 'b', 'a', 'c']  # node -> char
s = "abc"
print(count_prefix_occurrences(n, edges, labels, s))