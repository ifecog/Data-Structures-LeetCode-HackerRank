"""On a 2D plane, we place n stones at some integer coordinate points. Each coordinate point may have at most one stone.

A stone can be removed if it shares either the same row or the same column as another stone that has not been removed.

Given an array stones of length n where stones[i] = [xi, yi] represents the location of the ith stone, return the largest possible number of stones that can be removed."""

def removeStones(stones: list[list[int]]) -> int:
    n = len(stones)
    parent = {}
    
    def find(x):
        if parent[x] != x:
            parent[x] = find(parent[x])
        return parent[x]
    
    def union(x, y):
        parent.setdefault(x, x)
        parent.setdefault(y, y)
        
        px, py = find(x), find(y)
        if px != py:
            parent[py] = px
            
    # Union stones that have the same parent
    for x, y in stones:
        union(x, ~y)
    
    # Count number of connected components
    roots = set()
    for x, y in stones:
        roots.add(find(x))
    
    return n - len(roots)

stones = [[0,0],[0,1],[1,0],[1,2],[2,1],[2,2]]
print(removeStones(stones))

# class Solution:
#     def removeStones(self, stones: List[List[int]]) -> int:
#         n = len(stones)
#         parent = {}
        
#         def find(x):
#             if parent[x] != x:
#                 parent[x] = find(parent[x])  # Path compression
#             return parent[x]
        
#         def union(x, y):
#             parent.setdefault(x, x)
#             parent.setdefault(y, y)
            
#             root_x = find(x)
#             root_y = find(y)
            
#             if root_x != root_y:
#                 parent[root_y] = root_x
        
#         # Union stones that share the same row or column
#         for x, y in stones:
#             # Use ~y to differentiate row and column indices
#             # (since y could be same as some x value)
#             union(x, ~y)  # ~y = -(y+1) creates a unique value for columns
        
#         # Count number of connected components
#         roots = set()
#         for x, y in stones:
#             roots.add(find(x))
        
#         # Maximum stones we can remove = total stones - number of components
#         return n - len(roots)

