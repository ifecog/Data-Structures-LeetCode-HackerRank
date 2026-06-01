"""The thief has found himself a new place for his thievery again. There is only one entrance to this area, called root.

    Besides the root, each house has one and only one parent house. After a tour, the smart thief realized that all houses in this place form a binary tree. It will automatically contact the police if two directly-linked houses were broken into on the same night.

    Given the root of the binary tree, return the maximum amount of money the thief can rob without alerting the police.
"""
from typing import Optional
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
        
def rob(root: Optional[TreeNode]):
    memo = {}
       
    # Recursive helper function
    def helper(node):
        if not node:
            return 0
        if node in memo:
            return memo[node]
        
        # Option 1: Rob root node, skip children, and rob grandchildren
        rob_root = node.val
        if node.left:
            rob_root += helper(node.left.left) + helper(node.left.right)
        if node.right:
            rob_root += helper(node.right.left) + helper(node.right.right)
            
        # Option 2: Rob children
        rob_children = helper(node.left) + helper(node.right)
        ans = max(rob_root, rob_children)
        
        memo[node] = ans
        return ans
    
    # return f"{helper(root):b}"
    return helper(root)


# Tree construction for the test
root = TreeNode(3)
root.left = TreeNode(4)
root.right = TreeNode(5)
root.left.left = TreeNode(1)
root.left.right = TreeNode(3)
root.right.right = TreeNode(1)

print(rob(root))