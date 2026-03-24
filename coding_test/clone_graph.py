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
from collections import deque

class Node:
    def __init__(self, val=0, neighbors=None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
        
def cloneGraph(node):
    if not node:
        return None # If the input graph is empty, return None
    
    # Dictionary to map original nodes -> their cloned counterparts   
    old_to_new = {node: Node(node.val)}
    
    # Initialiize BFS queue with the starting node
    queue = deque([node])
    
    while queue:
        curr_node = queue.popleft()
        
        for neighbor in curr_node.neighbors:
            # If this neighbor hasn't  been cloned yet, create its clone
            if neighbor not in old_to_new:
                old_to_new[neighbor] = Node(neighbor.val)
                queue.append(neighbor) # add it to the queue for further traversal
            
            # Link the cloned neighbor to the cloned current node
            old_to_new[curr_node].neighbors.append(old_to_new[neighbor])
            
    # Return the clone of the original starting node
    return old_to_new[node]
                
            
# Create an example graph:
# 1 -- 2
# |    |
# 4 -- 3

n1, n2, n3, n4 = Node(1), Node(2), Node(3), Node(4)
n1.neighbors = [n2, n4]
n2.neighbors = [n1, n3]
n3.neighbors = [n2, n4]
n4.neighbors = [n1, n3]

# Clone the graph
clone = cloneGraph(n1)

# Verify the clone
print(clone.val)                      # 1
print([n.val for n in clone.neighbors])  # [2, 4]
print(clone is n1)