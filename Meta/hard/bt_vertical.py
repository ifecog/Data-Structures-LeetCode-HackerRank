"""Given the root of a binary tree, calculate the vertical order traversal of the binary tree.

For each node at position (row, col), its left and right children will be at positions (row + 1, col - 1) and (row + 1, col + 1) respectively. The root of the tree is at (0, 0).

The vertical order traversal of a binary tree is a list of top-to-bottom orderings for each column index starting from the leftmost column and ending on the rightmost column. There may be multiple nodes in the same row and same column. In such a case, sort these nodes by their values.

Return the vertical order traversal of the binary tree."""
from collections import defaultdict

class TreeNode:
    def __init__(self, val=0):
        self.val = val
        self.left = None
        self.right = None

def verticalOrderTraversal(root):
    nodes = []
    
    def dfs(node, row, col):
        if not node:
            return
        
        nodes.append((col, row, node.val))
        dfs(node.left, row + 1, col - 1)
        dfs(node.right, row + 1, col + 1)
    
    dfs(root, 0, 0)
    
    # Sort by column, then row,  then value
    nodes.sort()
    
    # Build as an adjacency list
    res = defaultdict(list)
    for col, row, val in nodes:
        res[col].append(val)
        
    return [res[col] for col in sorted(res)]
        

root = TreeNode(3)
root.left = TreeNode(9)
root.right = TreeNode(20)
root.right.left = TreeNode(15)
root.right.right = TreeNode(7)

print(verticalOrderTraversal(root))