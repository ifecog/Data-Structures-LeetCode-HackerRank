"""You are given the root of a binary tree. We install cameras on the tree nodes where each camera at a node can monitor its parent, itself, and its immediate children.

Return the minimum number of cameras needed to monitor all nodes of the tree."""

"""The function dfs(node) analyzes a node in the tree and decides:

        Does this node need a camera?

        Does this node have a camera?

        Or is this node already covered by someone else’s camera?

        To make this decision, it recursively checks its children first (postorder traversal).
"""

# 0 - needs camera
# 1 - has camera
# 2 - covered

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def minCameraCover(root):
    cameras = 0
    
    def dfs(node):
        nonlocal cameras
        
        if not node:
            return 2  # Null nodes are considered covered
        
        left = dfs(node.left)
        right = dfs(node.right)
        
        if left == 0 or right == 0:  # If any child needs a camera
            cameras += 1
            return 1  # Place a camera here
        
        if left == 1 or right == 1:  # If any child has a camera
            return 2  # This node is covered
        
        return 0  # Otherwise, this node needs a camera
    
    root_state = dfs(root)
    if root_state == 0:  # Root still needs a camera
        cameras += 1
    
    return cameras


# Example usage:
# Construct binary tree:
#        0
#       / \
#      0   0
#     /
#    0
root = TreeNode(0)
root.left = TreeNode(0)
root.right = TreeNode(0)
root.left.left = TreeNode(0)

print(minCameraCover(root))  # Output: 2
