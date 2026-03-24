"""Given the root of a binary tree, each node in the tree has a distinct value.

After deleting all nodes with a value in to_delete, we are left with a forest (a disjoint union of trees).

Return the roots of the trees in the remaining forest. You may return the result in any order"""
from typing import Optional

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right    
        
def delNodes(root: Optional[TreeNode], to_delete: list[int]):
    del_set = set(to_delete)
    forest = []
    
    def dfs(node, parent_deleted):
        if not node:
            return None
        
        # Check if current nonde should be deleted
        node_deleted = node.val in del_set
        
        # If parent wwas deleted and the current node is not,
        # this node becomes a new root in the forest
        if parent_deleted and not node_deleted:
            forest.append(node)
            
        node.left = dfs(node.left, node_deleted)
        node.right = dfs(node.right, node_deleted)
        
        # If current node is deleted, return None to discononect it from the tree
        return None if node_deleted else node
    
    # Root has no parent, so parent_deleted = True
    dfs(root, True)
    return forest