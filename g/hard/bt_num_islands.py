"""Given a Binary tree having nodes with value 0 and 1. write a function to return the number of islands ?"""

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
        
def countIslands(root):
    def dfs(node, parent_is_land):
        if not node:
            return 0
        
        islands = 0
        
        # If current node is land and the parent is water, we'vw found the start of a new island
        if node.val == 1 and not parent_is_land:
            islands += 1
        
        is_land = (node.val == 1)
        
        # DFS on children
        dfs(node.left, is_land)
        dfs(node.right, is_land)
        
        return islands
    
    return dfs(root, False)


root = TreeNode(1)
root.left = TreeNode(1)
root.right = TreeNode(0)
root.right.left = TreeNode(1)
root.right.right = TreeNode(1)

print(countIslands(root))