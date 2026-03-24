"""You are given the root of a binary tree with unique values, and an integer start. At minute 0, an infection starts from the node with value start.

Each minute, a node becomes infected if:

    The node is currently uninfected.
    The node is adjacent to an infected node.

Return the number of minutes needed for the entire tree to be infected."""

from collections import defaultdict, deque

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
        
def amountOfTime(root, start):
    # Convert the tree to oan undirected graph
    graph = defaultdict(list)
    
    def build_graph(node, parent=None):
        if node:
            if parent:
                graph[node.val].append(parent.val)
                graph[parent.val].append(node.val)
            
            build_graph(node.left, node)
            build_graph(node.right, node)
            
    build_graph(root)
    
    # BFS
    visited = set()
    queue = deque([start])
    time = -1
    
    while queue:
        for _ in range(len(queue)):
            node = queue.popleft()
            visited.add(node)
            
            for neighbor in graph[node]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)
                    
        time += 1 # Each level = 1 minute
        
    return time


root = TreeNode(1)
root.left = TreeNode(5)
root.right = TreeNode(3)
root.left.right = TreeNode(4)
root.right.left = TreeNode(10)
root.right.right = TreeNode(6)
root.left.right.left = TreeNode(9)
root.left.right.right = TreeNode(2)

print(amountOfTime(root, 3))
