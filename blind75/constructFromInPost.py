"""Given two integer arrays inorder and postorder where inorder is the inorder traversal of a binary tree and postorder is the postorder traversal of the same tree, construct and return the binary tree."""

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
        
def buildTree(inorder, postorder):
    inorder_idx = {val: idx for idx, val in enumerate(inorder)}
    post_idx = len(postorder) - 1
    
    def helper(left, right):
        nonlocal post_idx
        
        if left > right:
            return None
        
        root_val = postorder[post_idx]
        post_idx -= 1
        
        root = TreeNode(root_val)
        
        idx = inorder_idx[root_val]
        root.right = helper(idx + 1, right)
        root.left = helper(left, idx - 1)
        
        return root
    
    return helper(0, len(inorder) - 1)

def print_tree(root):
    if not root:
        return []
    return [root.val] + print_tree(root.left) + print_tree(root.right)

inorder = [9,3,15,20,7]
postorder = [9,15,7,20,3]
tree = buildTree(inorder, postorder)
print(print_tree(tree))