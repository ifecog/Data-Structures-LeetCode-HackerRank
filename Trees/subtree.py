"""
    Given the roots of two binary trees root and subRoot, return true if there is a subtree of root with the same structure and node values of subRoot and false otherwise.

    A subtree of a binary tree tree is a tree that consists of a node in tree and all of this node's descendants. The tree tree could also be considered as a subtree of itself.
    """
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right   
    
def isSubTree(root, subroot):
    if not subroot:
        return True
    if not root:
        return False
    
    def is_identical(root1, root2):
        if not root1 and not root2:
            return True
        if not root1 or not root2:
            return False
        return(
            root1.val == root2.val and
            is_identical(root1.left, root2.left) and
            is_identical(root1.right, root2.right)
        )
        
    if is_identical(root, subroot):
        return True
    
    return isSubTree(root.left, subroot) or isSubTree(root.right, subroot)


root = TreeNode(3)
root.left = TreeNode(4)
root.right = TreeNode(5)
root.left.left = TreeNode(1)
root.left.right = TreeNode(2)

# Constructing the subtree:
#    4
#   / \
#  1   2
subRoot = TreeNode(4)
subRoot.left = TreeNode(1)
subRoot.right = TreeNode(2)

# Check if subRoot is a subtree of root
print(isSubTree(root, subRoot))

