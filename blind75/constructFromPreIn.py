"""Given two integer arrays preorder and inorder where preorder is the preorder traversal of a binary tree and inorder is the inorder traversal of the same tree, construct and return the binary tree."""

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
        
def buildTree(preorder, inorder):
    inorder_index = {val: idx for idx, val in enumerate(inorder)}
    pre_idx = 0
    
    def helper(left, right):
        nonlocal pre_idx
        
        if left > right:
            return None # No nodes in this range
        
        root_val = preorder[pre_idx]
        pre_idx += 1
        
        root = TreeNode(root_val)
        
        # Build left and right subtrees
        idx = inorder_index[root_val]
        root.left = helper(left, idx - 1)
        root.right = helper(idx + 1, right)
        
        return root
    
    return helper(0, len(inorder) - 1)

def print_tree(root):
    if not root:
        return []
    return [root.val] + print_tree(root.left) + print_tree(root.right)

preorder = [3, 9, 20, 15, 7]
inorder  = [9, 3, 15, 20, 7]

tree = buildTree(preorder, inorder)

print(print_tree(tree))
