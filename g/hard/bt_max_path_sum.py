"""A path in a binary tree is a sequence of nodes where each pair of adjacent nodes in the sequence has an edge connecting them. A node can only appear in the sequence at most once. Note that the path does not need to pass through the root.

The path sum of a path is the sum of the node's values in the path.

Given the root of a binary tree, return the maximum path sum of any non-empty path."""
from typing import Optional

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
        
def maxPathSum(root: Optional[TreeNode]) -> int:
    max_sum = float('-inf')
    
    def dfs(node):
        nonlocal max_sum
        
        if not node:
            return 0
        
        # Max path sum for the left and right children
        left_gain = max(dfs(node.left), 0)
        right_gain = max(dfs(node.right), 0)
        
        # Path through the current node
        curr_path_sum = node.val + left_gain + right_gain
        
        # Update the global max
        max_sum = max(max_sum, curr_path_sum)
        
        # Return the best path extending to the parent
        return node.val + max(left_gain, right_gain)
    
    dfs(root)
    return max_sum

# Build the tree:
#     -10
#     /  \
#    9   20
#       /  \
#      15   7

root = TreeNode(-10)
root.left = TreeNode(9)
root.right = TreeNode(20)
root.right.left = TreeNode(15)
root.right.right = TreeNode(7)

# Call function
print(maxPathSum(root))  # Output: 42


# Build the tree:
#     -10
#     /  \
#    9   20
#       /  \
#      15   7

root = TreeNode(-10)
root.left = TreeNode(9)
root.right = TreeNode(20)
root.right.left = TreeNode(15)
root.right.right = TreeNode(7)

# Call function
print(maxPathSum(root))  # Output: 42
