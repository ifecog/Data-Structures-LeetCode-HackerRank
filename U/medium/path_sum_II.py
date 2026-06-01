"""Given the root of a binary tree and an integer targetSum, return all root-to-leaf paths where the sum of the node values in the path equals targetSum. Each path should be returned as a list of the node values, not node references.

A root-to-leaf path is a path starting from the root and ending at any leaf node. A leaf is a node with no children."""


from typing import Optional

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
        

def hasPathSum(root: Optional[TreeNode], targetSum: int) -> list[list[int]]:
    res = []
    
    def dfs(node, curr_path, curr_sum):
        if not node:
            return
        
        curr_path.append(node.val)
        curr_sum += node.val
        
        # Check if leaf and sum matches
        if not node.left and not node.right and curr_sum == targetSum:
            res.append(curr_path[:])
            
        dfs(node.left, curr_path, curr_sum)
        dfs(node.right, curr_path, curr_sum)
        
        curr_path.sum
    
    return res