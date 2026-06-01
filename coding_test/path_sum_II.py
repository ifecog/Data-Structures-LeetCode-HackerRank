"""Given the root of a binary tree and an integer targetSum, return all root-to-leaf paths where the sum of the node values in the path equals targetSum. Each path should be returned as a list of the node values, not node references.

A root-to-leaf path is a path starting from the root and ending at any leaf node. A leaf is a node with no children."""


from typing import Optional

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def hasPathSum2(root: Optional[TreeNode], targetSum: int) -> list[list[int]]:
    res = []

    def backtrack(node, path, curr_sum):
        if not node:
            return

        path.append(node.val)
        curr_sum += node.val

        # Check if it's a leaf node and the sum matches
        if not node.left and not node.right and curr_sum == targetSum:
            res.append(path[:])

        # Recurse
        backtrack(node.left, path, curr_sum)
        backtrack(node.right, path, curr_sum)
        
        # Backtrack: remove current node before returning to parent
        path.pop()
        
    backtrack(root, [], 0)
    return res

# --- Example Usage ---
# Constructing the following tree:
#       5
#      / \
#     4   8
#    /   / \
#   11  13  4
#  /  \    / \
# 7    2  5   1

root = TreeNode(5)
root.left = TreeNode(4, TreeNode(11, TreeNode(7), TreeNode(2)), None)
root.right = TreeNode(8, TreeNode(13), TreeNode(4, TreeNode(5), TreeNode(1)))

target = 22
print(f"Paths with sum {target}:", hasPathSum2(root, target))
# Output: [[5, 4, 11, 2], [5, 8, 4, 5]]