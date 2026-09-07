class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
        
def island_sizes(root):
    sizes = []
    
    def count_island_node(node):
        if not node or node.val == 0:
            return 0
        
        # Count island node
        count = 1
        
        # Count connected island nodes
        count += count_island_node(node.left)
        count += count_island_node(node.right)
        
        return count
    
    def dfs(node, parent_is_land) -> None:
        if not node:
            return
        
        # If this node starts a new isla
        if node.val == 1 and not parent_is_land:
            size = count_island_node(node)
            sizes.append(size)
        
        # Continue traversal
        is_land = (node.val == 1)
        dfs(node.left, is_land)
        dfs(node.right, is_land) 
   
    dfs(root, False) 
    return sizes


root = TreeNode(1)
root.left = TreeNode(1)
root.right = TreeNode(0)
root.right.left = TreeNode(1)
root.right.right = TreeNode(1)

print(island_sizes(root))