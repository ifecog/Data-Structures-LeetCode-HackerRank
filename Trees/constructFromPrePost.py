"""Given two integer arrays, preorder and postorder where preorder is the preorder traversal of a binary tree of distinct values and postorder is the postorder traversal of the same tree, reconstruct and return the binary tree.

If there exist multiple answers, you can return any of them."""

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
        
        
def constructFromPrePost(preorder, postorder):
    if not preorder:
        return None
    
    root_val = preorder[0]
    root = TreeNode(root_val)
    if len(preorder) == 1:
        return root
    
    # Identify the left subtree size using preorder[1]in postorder
    left_root_val = preorder[1]
    left_size = postorder.index(left_root_val) + 1 # +1 to include the node 
    
    # Split into left and right parts
    left_preorder = preorder[1:1+left_size]
    right_preorder = preorder[1+left_size:]
    left_postorder = postorder[:left_size]
    right_postorder = postorder[left_size:-1] # exclude root
    
    # Recursively construct subtrees
    root.left = constructFromPrePost(left_preorder, left_postorder)
    root.right = constructFromPrePost(right_preorder, right_postorder)
    
    return root


def print_tree(root):
    if not root:
        return []
    return [root.val] + print_tree(root.left) + print_tree(root.right)

pre = [1, 2, 4, 5, 3, 6, 7]
post = [4, 5, 2, 6, 7, 3, 1]
tree = constructFromPrePost(pre, post)

print(print_tree(tree))