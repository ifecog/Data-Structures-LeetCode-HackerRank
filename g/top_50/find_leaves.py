"""Given the root of a binary tree, collect a tree's nodes as if you were doing this:

Collect all the leaf nodes.
Remove all the leaf nodes.
Repeat until the tree is empty."""

"""Here is the approach: We go from bottom -> top (root). Every node initially has an height of 0. When they are removed and their parents become leaves, the height of the parents increase by one... and so on, on both sides, until we get to the root"""


# leaf nodes have  0 height
# Parent nodes have 1 + max(children height) height
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def findLeaves(root):
    res = [] # the indexes of this list are the heights
    
    # Post order DFS
    def dfs(node):
        if not node:
            return -1
        
        left_height = dfs(node.left)
        right_height = dfs(node.right)

        height = 1 + max(left_height, right_height)
        
        if height == len(res):
            res.append([])
        res[height].append(node.val)
    
        return height
    
    dfs(root)
    return res


root = TreeNode(1)
root.left = TreeNode(2)
root.right = TreeNode(3)
root.left.left = TreeNode(4)
root.left.right = TreeNode(5)
print(findLeaves(root))