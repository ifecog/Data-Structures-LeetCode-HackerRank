"""Given a reference of a node in a connected undirected graph.

Return a deep copy (clone) of the graph.

Each node in the graph contains a value (int) and a list (List[Node]) of its neighbors.

class Node {
    public int val;
    public List<Node> neighbors;
}
 

Test case format:

For simplicity, each node's value is the same as the node's index (1-indexed). For example, the first node with val == 1, the second node with val == 2, and so on. The graph is represented in the test case using an adjacency list.

An adjacency list is a collection of unordered lists used to represent a finite graph. Each list describes the set of neighbors of a node in the graph.

The given node will always be the first node with val = 1. You must return the copy of the given node as a reference to the cloned graph."""
class Node:
    def __init__(self, val=0, neighbors=None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
        
def cloneGraph(node):
    if not node:
        return None
    
    old_to_new = {}  # original -> copy mapping
    
    def dfs(curr):
        if curr in old_to_new:
            return old_to_new[curr]
        
        # Clone the current node
        copy = Node(curr.val)  # Using curr.val (fixed)
        old_to_new[curr] = copy
        
        # Clone neighbors recursively
        for neighbor in curr.neighbors:
            copy.neighbors.append(dfs(neighbor))
        
        return copy
    
    return dfs(node)
        
        
from collections import deque

def cloneGraphBFS(node):
    if not node:
        return None
    
    old_to_new = {node: Node(node.val)}
    queue = deque([node])
    
    while queue:
        curr = queue.popleft()
        
        for neighbor in curr.neighbors:
            if neighbor not in old_to_new:
                old_to_new[neighbor] = Node(neighbor.val)
                queue.append(neighbor)
            
            # Add neighbor to current node's copy
            old_to_new[curr].neighbors.append(old_to_new[neighbor])
    
    return old_to_new[node]