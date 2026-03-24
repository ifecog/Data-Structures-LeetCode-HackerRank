"""You have a binary tree with a small defect. There is exactly one invalid node where its right child incorrectly points to another node at the same depth but to the invalid node's right.

Given the root of the binary tree with this defect, root, return the root of the binary tree after removing this invalid node and every node underneath it (minus the node it incorrectly points to).

Custom testing:

The test input is read as 3 lines:

TreeNode root
int fromNode (not available to correctBinaryTree)
int toNode (not available to correctBinaryTree)
After the binary tree rooted at root is parsed, the TreeNode with value of fromNode will have its right child pointer pointing to the TreeNode with a value of toNode. Then, root is passed to correctBinaryTree."""
from collections import defaultdict

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
        
class Solution:
    def correctBinaryTree(self, root: TreeNode) -> TreeNode:
        # Set to track nodes already visited in a right-to-left traversal
        visited = set()
        
        def dfs(node):
            if not node:
                return None
            
            # Check if the right child points to a node already visited at the same level
            # In a right-to-left DFS, if node.right is already in visited, 'node' is the defect
            if node.right and node.right in visited:
                return None
            
            # Add current node to visited
            visited.add(node)
            
            # CRITICAL: Traverse RIGHT first, then LEFT
            # This ensures that nodes to the right are visited before the defective node
            node.right = dfs(node.right)
            node.left = dfs(node.left)
            
            return node
            
        return dfs(root)
