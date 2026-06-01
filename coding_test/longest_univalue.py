"""Given the root of a binary tree, return the length of the longest path, where each node in the path has the same value. This path may or may not pass through the root.

The length of the path between two nodes is represented by the number of edges between them."""

from typing import Optional
from collections import defaultdict

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def longestUnivaluePath(root: Optional[TreeNode]) -> int:
    if not root:
        return 0
    
    max_length = 0
    
    def dfs(node):
        nonlocal max_length
        
        if not node:
            return 0
        
        # Get the longest path from left and right children
        left_length = dfs(node.left)
        right_length = dfs(node.right)
        
        # If left child has same value, extend, else, reset to 0
        if node.left and node.left.val == node.val:
            left_path = left_length + 1
        else:
            left_path = 0
            
        # Do the same for the right child
        if node.right and node.right.val == node.val:
            right_path = right_length + 1
        else:
            right_path = 0
            
        # Update max length
        max_length = max(max_length, left_path + right_path)
        
        return max(left_path, right_path)
    
    dfs(root)
    return max_length


root = TreeNode(5)
root.left = TreeNode(4)
root.right = TreeNode(5)
root.left.left = TreeNode(1)
root.left.right = TreeNode(1)
root.right.right = TreeNode(5)

print(longestUnivaluePath(root))  # Output: 2