"""
In a directed graph, we start at some node and every turn, walk along a directed edge of the graph.  If we reach a node that is terminal (that is, it has no outgoing directed edges), we stop.

Now, say our starting node is eventually safe if and only if we must eventually walk to a terminal node.  More specifically, there exists a natural number K so that for any choice of where to walk, we must have stopped at a terminal node in less than K steps.

Which nodes are eventually safe?  Return them as an array in sorted order.

The directed graph has N nodes with labels 0, 1, ..., N-1, where N is the length of graph.  The graph is given in the following form: graph[i] is a list of labels j such that (i, j) is a directed edge of the graph.
Note:

graph will have length at most 10000.
The number of edges in the graph will not exceed 32000.
Each graph[i] will be a sorted list of different integers, chosen within the range [0, graph.length - 1]."""
from collections import defaultdict, deque


def eventualSafeNodes(graph: list[list[int]]) -> list[int]:
    n = len(graph)
    
    # State: 0 = unvisited, 1 = visiting, 2 = safe
    state = [0] * n
    
    def dfs(node) -> bool:
        if state[node] == 1:
            return False # cycle detected
        if state[node] == 2:
            return True
        
        state[node] = 1
        
        for neigh in graph[node]:
            if not dfs(neigh):
                return False
        
        state[node] = 2 # Mark as safe
        return True
    
    return [i for i in range(n) if dfs(i)]
    

graph = [[1,2],[2,3],[5],[0],[5],[],[]]
print(eventualSafeNodes(graph))