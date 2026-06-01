"""Given a root node reference of a BST and a key, delete the node with the given key in the BST. Return the root node reference (possibly updated) of the BST.

Basically, the deletion can be divided into two stages:

Search for a node to remove.
If the node is found, delete the node.
"""

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
        
def deleteNode(root: TreeNode, key: int) -> TreeNode:
    if not root:
        return None
    
    if key < root.val:
        root.left = deleteNode(root.left, key)
    
    elif key > root.val:
        root.right = deleteNode(root.right, key)
    
    else:
        # 1. node has 0 or 1 children
        if not root.left:
            return root.right
        if not root.right:
            return root.left
        
        # 3. node has 2 children
        successor = root.right
        while successor.left:
            successor = successor.left
            
        root.val = successor.val
        root.right = deleteNode(root.right, successor.val)
        
    return root


root = TreeNode(5)
root.left = TreeNode(3)
root.right = TreeNode(6)
root.left.left = TreeNode(2)
root.left.right = TreeNode(4)
root.right.right = TreeNode(7)
key = 7
a = deleteNode(root, key)
print(a.val)

