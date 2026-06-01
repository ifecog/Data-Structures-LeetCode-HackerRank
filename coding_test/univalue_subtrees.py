"""Given a binary tree, count the number of uni-value subtrees.
A Uni-value subtree means all nodes of the subtree have the same value."""


from typing import Optional

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def countUnivalSubtrees(root: Optional[TreeNode]) -> int:
    if not root:
        return 0
    
    count = 0
    
    def dfs(node):
        nonlocal count
        
        if not node:
            return True
    
        # Check left and right subtrees
        left_is_unival = dfs(node.left)
        right_is_unival = dfs(node.right)
        
        # Current node is unival if:
        # 1. Both left and right are unival
        # 2. Left child value equals current (or left is None)
        # 3. Right child value equals current (or right is None)
        if left_is_unival and right_is_unival:
            if (not node.left or node.left.val == node.val) and \
                (not node.right or node.right.val == node.val):
                    count += 1
                    return True
                
        return False
    
    dfs(root)
    return count


# Example usage:
# Example 1:
#       5
#      / \
#     1   5
#    / \   \
#   5   5   5
# Output: 4 (leaf nodes: 5,5,5 and bottom 5? Actually count all)

root = TreeNode(5)
root.left = TreeNode(1)
root.right = TreeNode(5)
root.left.left = TreeNode(5)
root.left.right = TreeNode(5)
root.right.right = TreeNode(5)

print(countUnivalSubtrees(root))  # Output: 4