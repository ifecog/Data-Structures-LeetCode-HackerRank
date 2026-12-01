"""You are given the root of a binary tree with unique values, and an integer start. At minute 0, an infection starts from the node with value start.

Each minute, a node becomes infected if:

    The node is currently uninfected.
    The node is adjacent to an infected node.

Return the number of minutes needed for the entire tree to be infected."""

from collections import defaultdict, deque
from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
        
def amountOfTime(root: Optional[TreeNode], start):
    # Convert the tree to an undirected graph
    graph = defaultdict(list)
    
    def build_graph(node, parent=None):
        if node:
            if parent:
                graph[node.val].append(parent.val)
                graph[parent.val].append(node.val)
            build_graph(node.left, node)
            build_graph(node.right, node)
    
    build_graph(root)
    
    # Use BFS approach
    visited = set()
    queue = deque([start])
    minutes = -1
    
    while queue:
        level_length = len(queue)
        
        for _ in range(level_length):
            node = queue.popleft()
            visited.add(node)
            
            for neighbor in graph[node]:
                if neighbor not in visited:
                    queue.append(neighbor)
                    
        minutes += 1
        
    return minutes


root = TreeNode(1)
root.left = TreeNode(5)
root.right = TreeNode(3)
root.left.right = TreeNode(4)
root.right.left = TreeNode(10)
root.right.right = TreeNode(6)
root.left.right.left = TreeNode(9)
root.left.right.right = TreeNode(2)

print(amountOfTime(root, 3))


# Check inform_emplyees in g/medium
