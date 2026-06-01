"""Given a directed acyclic graph (DAG) of n nodes labeled from 0 to n - 1, find all possible paths from node 0 to node n - 1 and return them in any order.

The graph is given as follows: graph[i] is a list of all nodes you can visit from node i (i.e., there is a directed edge from node i to node graph[i][j]).
"""

def allPathsSourceTarget(graph: list[list[int]]) -> list[list[int]]:
    target = len(graph) - 1
    res = []
    
    def backtrack(node, path):
        if node == target:
            res.append(path[:])
            return
        
        # Explore outgoing edges
        for neigh in graph[node]:
            path.append(neigh)
            backtrack(neigh, path)
            path.pop()
    
    backtrack(0, [0])
    return res

graph = [[1,2],[3],[3],[]]
print(allPathsSourceTarget(graph))