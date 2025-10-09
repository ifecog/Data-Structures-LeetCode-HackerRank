"""Given a binary tree, determine if it is height-balanced."""

class TreeNode:
    def __init__(self, val=0, left=None,  right=None):
        self.val = val
        self.left = left
        self.right = right
        
def isBalanced(root):
    def dfs(node): # returns the height of the tree if balanced or -1
        if not node:
            return 0
        
        left = dfs(node.left)
        if left == -1:
            return -1
        
        right = dfs(node.right)
        if right == -1:
            return -1
        
        if abs(left - right) > 1:
            return -1
        
        return max(left, right) + 1
    
    return dfs(root) != -1


# Example 1: Balanced tree
root1 = TreeNode(1)
root1.left = TreeNode(2)
root1.right = TreeNode(3)
root1.left.left = TreeNode(4)
root1.left.right = TreeNode(5)

print(isBalanced(root1))  # ✅ Output: True


# Example 2: Unbalanced tree
root2 = TreeNode(1)
root2.left = TreeNode(2)
root2.left.left = TreeNode(3)

print(isBalanced(root2))  # ❌ Output: False

