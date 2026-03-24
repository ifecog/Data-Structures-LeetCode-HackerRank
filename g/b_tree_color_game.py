class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

from typing import Optional

def btreeGameWinningMove(self, root: Optional[TreeNode], n: int, x: int) -> bool:
    # Track sizes of left subtree, right subtree, parent area
    left_size = 0
    right_size = 0
    
    def dfs(node):
        """Return size of subtree rooted at node"""
        if not node:
            return 0
        
        left = dfs(node.left)
        right = dfs(node.right)
        
        # When we find node with value x, record its subtree sizes
        if node.val == x:
            nonlocal left_size, right_size
            left_size = left
            right_size = right
            
        return left + right + 1
    
    dfs(root)
    
    