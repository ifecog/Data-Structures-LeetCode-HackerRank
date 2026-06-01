"""Given the root of a binary tree, return the lowest common ancestor (LCA) of two given nodes, p and q. If either node p or q does not exist in the tree, return null. All values of the nodes in the tree are unique."""

class TreeNode:
    def __init__(self, val=0, left=None,  right=None):
        self.val = val
        self.left = left
        self.right = right

def lowestCommonAncestor(root, p, q):
    found_p = False
    found_q = False
    
    # Use postorder to traverse the left and right subtrees before processsing the current node
    def postorder(node):
        nonlocal found_p, found_q
        
        if not node:
            return None
        
        left = dfs(node.left)
        right = dfs(node.right)
               
        if node == p:
            found_p = True
            return node
        if node == q:
            found_q = True
            return node
        
        if left and right:
            return node
        
        return left if left else right
    
    lca = postorder(root)
    if found_p and found_q:
        return lca
    else:
        return None


# Build tree
root = TreeNode(3)
root.left = TreeNode(5)
root.right = TreeNode(1)
root.left.left = TreeNode(6)
root.left.right = TreeNode(2)
root.right.left = TreeNode(0)
root.right.right = TreeNode(8)
root.left.right.left = TreeNode(7)
root.left.right.right = TreeNode(4)

p = root.left        # Node with val 5
q = root.right.right # Node with val 8

res = lowestCommonAncestor(root, p, q)
print(res.val if res else "Not found")  # Output: 3
