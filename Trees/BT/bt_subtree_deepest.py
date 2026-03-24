"""Given the root of a binary tree, the depth of each node is the shortest distance to the root.

Return the smallest subtree such that it contains all the deepest nodes in the original tree.

A node is called the deepest if it has the largest depth possible among any node in the entire tree.

The subtree of a node is a tree consisting of that node, plus the set of all descendants of that node."""

from collections import deque

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
        
        
def subtree_with_all_deepest(root):
    # Approach with LCA
    def dfs(node):
        if not node:
            return (0, None) # (depth, lca)
        
        left_depth, left_lca = dfs(node.left)
        right_depth, right_lca = dfs(node.right)
        
        if left_depth > right_depth:
            return (left_depth + 1, left_lca)
        
        elif right_depth > left_depth:
            return (right_depth + 1, right_lca)
        
        # If both are equal, this node is the lca
        else:
            return (left_depth + 1, node)
        
    return dfs(root)[1]

# Example usage:
# Constructing a binary tree:
#        3
#       / \
#      5   1
#     / \ / \
#    6  2 0  8
#      / \
#     7   4
root = TreeNode(3)
root.left = TreeNode(5)
root.right = TreeNode(1)
root.left.left = TreeNode(6)
root.left.right = TreeNode(2)
root.right.left = TreeNode(0)
root.right.right = TreeNode(8)
root.left.right.left = TreeNode(7)
root.left.right.right = TreeNode(4)

# Find the smallest subtree with all the deepest 
subtree_root = subtree_with_all_deepest(root)
print(subtree_root.val)
    