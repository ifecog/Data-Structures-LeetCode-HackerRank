""""You are given a tree (i.e. a connected, undirected graph that has no cycles) rooted at node 0 consisting of n nodes numbered from 0 to n - 1. The tree is represented by a 0-indexed array parent of size n, where parent[i] is the parent of node i. Since node 0 is the root, parent[0] == -1.

You are also given a string s of length n, where s[i] is the character assigned to node i.

Return the length of the longest path in the tree such that no pair of adjacent nodes on the path have the same character assigned to them."""

from collections import defaultdict, deque


def longestPath(parent, s):
    n = len(parent)
    graph = defaultdict(list)
    for child, par in enumerate(parent):
        if par != -1:
            graph[par].append(child)
        
    # 1. Iterative preoorder traversal: parent always appear before children
    order = []
    queue = deque([0])
    while queue:
        node = queue.popleft()
        order.append(node)
        for child in graph[node]:
            queue.append(child)
            
    # 2. Process in reverse order so, children are processed before parents
    down = [1] * n # down[node] = 1 + max1 (best single downward chain from node)
    longest = 1
    
    for node in reversed(order):
        max1 = max2 = 0
        
        for child in graph[node]:
            if s[child] != s[node]:
                clen = down[child]
                if clen > max1:
                    max1, max2 = clen, max1
                elif clen > max2:
                    max2 = clen
        
        down[node] = 1 + max1
        longest = max(longest, 1 + max1 + max2)
    
    return longest

# Example usage
parent = [-1,0,0,1,1,2]
s = "abacbe"
print(longestPath(parent, s))  
    

"""What each variable means:

clen = "child length." For a given child, it's the length of the best downward chain starting at that child — i.e., down[child]. We only care about this child if s[child] != s[node], because if the characters match, this child can't extend a valid path through node at all.
max1 = the best (longest) chain length among node's children — the single best branch going down from node.
max2 = the second-best chain length among node's children — the next-best branch, from a different child.

Why do we need both? Because the answer (longest path) isn't just "how far can I go down one branch" — it's "what's the longest path that passes through this node," which means potentially combining two different branches: one going down-left, one going down-right, joined at node.

down[node] = 1 + max1. This is not the answer — it's "if I'm building a path that continues upward through this node's parent, how long is the best chain I can hand up?" You can only hand up one branch (a path can't fork), so you pick the single best one (max1), add 1 for node itself.
longest = the actual answer we're tracking globally. At each node, we check 1 + max1 + max2 — that's "this node itself, plus its best branch down one side, plus its best branch down the other side" — the longest path bending at this node. This can beat any single downward chain, which is why we track it separately from down[node]."""
    
            

