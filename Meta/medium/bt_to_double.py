from typing import Optional

class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
        
def treeToDoubleList(root: Optional[TreeNode]):
    if not root:
        return None
    
    first = None
    last = None
    
    def inorder(node):
        nonlocal first, last
        if not node:
            return
        
        inorder(node.left)
        
        # Visit node
        if not first:
            first = node # first node = smallest value
        else:
            # link previous and current
            last.right = node
            node.left = last
        
        last = node
        
        inorder(node.right)
        
    inorder(root)
    
    # Make it circular
    first.left = last
    last.right = first
    
    return first


# -------- Example usage --------
root = TreeNode(4)
root.left = TreeNode(2)
root.right = TreeNode(5)
root.left.left = TreeNode(1)
root.left.right = TreeNode(3)

head = treeToDoubleList(root)

def print_dll(head, count):
    curr = head
    result = []
    
    for _ in range(count):
        result.append(curr.val)
        curr = curr.right
    
    print(result)

# Print first 5 values (since circular)
print_dll(head, 5)
