"""Given the root of a binary tree and an integer targetSum, return the number of paths where the sum of the values along the path equals targetSum.

The path does not need to start or end at the root or a leaf, but it must go downwards (i.e., traveling only from parent nodes to child nodes)."""

from typing import Optional
from collections import defaultdict

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def pathSum(root: Optional[TreeNode], targetSum: int) -> int:
    if not root:
        return 0
    
    # Prefix sum mapping: prefix_sum -> frequency
    prefix_map = defaultdict(int)
    prefix_map[0] = 1  # Base case: sum 0 has 1 way
    
    def dfs(node, current_sum):
        if not node:
            return 0
        
        # Update current sum
        current_sum += node.val
        
        # Count paths ending at current node with sum = targetSum
        count = prefix_map[current_sum - targetSum]
        
        # Add current prefix sum to map
        prefix_map[current_sum] += 1
        
        # Recurse to children
        count += dfs(node.left, current_sum)
        count += dfs(node.right, current_sum)
        
        # Backtrack: remove current prefix sum
        prefix_map[current_sum] -= 1
        
        return count
    
    return dfs(root, 0)


# Example usage:
#       10
#      /  \
#     5   -3
#    / \    \
#   3   2    11
#  / \   \
# 3  -2   1
# targetSum = 8

root = TreeNode(10)
root.left = TreeNode(5)
root.right = TreeNode(-3)
root.left.left = TreeNode(3)
root.left.right = TreeNode(2)
root.left.left.left = TreeNode(3)
root.left.left.right = TreeNode(-2)
root.left.right.right = TreeNode(1)
root.right.right = TreeNode(11)

print(pathSum(root, 8))  # Output: 3
# Paths:
# 1. 5 → 3
# 2. 5 → 2 → 1
# 3. 10 → 5 → 3 → -2? No that's 16
# Actually: 10 → 5 → 3 → -2? 10+5+3-2=16
# Let me recalc: The 3 paths are:
# 5 → 3 (5+3=8)
# 5 → 2 → 1 (5+2+1=8)
# 10 → 5 → 3 → -2? No that's 16. Actually 10 → -3 → 11? That's 18.
