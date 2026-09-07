"""In this problem, a rooted tree is a directed graph such that, there is exactly one node (the root) for which all other nodes are descendants of this node, plus every node has exactly one parent, except for the root node which has no parents.

The given input is a directed graph that started as a rooted tree with n nodes (with distinct values from 1 to n), with one additional directed edge added. The added edge has two different vertices chosen from 1 to n, and was not an edge that already existed.

The resulting graph is given as a 2D-array of edges. Each element of edges is a pair [ui, vi] that represents a directed edge connecting nodes ui and vi, where ui is a parent of child vi.

Return an edge that can be removed so that the resulting graph is a rooted tree of n nodes. If there are multiple answers, return the answer that occurs last in the given 2D-array."""

def findRedundantDirectedConnection(edges):
    n = len(edges)
    parent = {}
    candidate1 = candidate2 = None
    
    # 1. Find node with 2 parents
    for u, v in edges:
        if v in parent:
            candidate1 = [parent[v], v] # first edge to v
            candidate2 = [u, v] # second edge to v
            break
        parent[v] = u
        
    # 2. Union find to detect cycles
    uf_parent = list(range(n+1))
    
    def find(x):
        if uf_parent[x] != x:
            uf_parent[x] = find(uf_parent[x])
        return uf_parent[x]
    
    def union(x, y):
        px, py = find(x), find(y)
        if px == py:
            return False
        uf_parent[py] = px
        return True    
    
    # Process edges, skipping candidate2 if it exists
    for u, v in edges:
        if [u, v] == candidate2:
            continue
        
        if not union(u, v): # cycle detected
            if candidate1: # both issues exist, remove candidate1
                return candidate1
            else: # only cycle issue, return current edge
                return [u, v]
    
    # No cycle, candidate 2 is the problem
    return candidate2


edges = [[1,2],[1,3],[2,3]]
print(findRedundantDirectedConnection(edges))
                