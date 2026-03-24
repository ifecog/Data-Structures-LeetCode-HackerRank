"""Given the root of a binary tree, return the zigzag level order traversal of its nodes' values. (i.e., from left to right, then right to left for the next level and alternate between)."""
from typing import Optional
from collections import deque

class TreeNode:
    def __init__(self, x):
        self.val = x
        self.left = None
        self.right = None
        

def zigzagLevelOrder(root: Optional[TreeNode]):
    if not root: return []
    
    queue = deque([root])
    left_to_right = True
    res = []
    
    while queue:
        level_length = len(queue)
        level_nodes = []
        
        for _ in range(level_length):
            node = queue.popleft()
            level_nodes.append(node.val)
        
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        
        if not left_to_right:
            level_nodes.reverse()
              
        res.append(level_nodes)
        left_to_right = not left_to_right  # flip direction
    
    return res


root = TreeNode(3)
root.left = TreeNode(9)
root.right = TreeNode(20)
root.right.left = TreeNode(15)
root.right.right = TreeNode(7)
print(zigzagLevelOrder(root))