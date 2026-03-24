"""Given the root of a binary tree and an integer targetSum, return true if the tree has a root-to-leaf path such that adding up all the values along the path equals targetSum.

A leaf is a node with no children."""

from collections import deque

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
        
def hasPathSum(root: TreeNode, targetSum):
    if not root:
        return False
    
    queue = deque([(root, root.val)])
    
    while queue:
        node, curr_sum = queue.popleft()
        
        # If leaf node, check current sum
        if not node.left and not node.right:
            if curr_sum == targetSum:
                return True
            
        if node.left:
            queue.append((node.left, curr_sum + node.left.val))
        if node.right:
            queue.append((node.right, curr_sum + node.right.val))
    
    return False


# Example usage
root = TreeNode(5)
root.left = TreeNode(4)
root.right = TreeNode(8)

root.left.left = TreeNode(11)
root.left.left.left = TreeNode(7)
root.left.left.right = TreeNode(2)

root.right.left = TreeNode(13)
root.right.right = TreeNode(4)
root.right.right.right = TreeNode(1)

print(hasPathSum(root, 22))