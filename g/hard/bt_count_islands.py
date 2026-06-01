"""Given a binary tree where each node contains a value, analyze the 'islands'—maximal connected components of nodes that share the same value. Your task is to count how many such islands exist, how large they are, and how different value-based regions form across the tree. Islands are determined strictly by parent–child connectivity.

Input:

nodes = [1, 1, 0, 1, 1, null, 0]
Output:

2 islands total: 1 island of value 1, 1 island of value 0

Explanation: Tree structure:

All 1s are connected through parent–child links, forming a single island of value 1 (size 4). The two 0s are connected to each other and form a single island of value 0 (size 2). Therefore, the tree has 2 islands total.

Constraints:

The number of nodes in the tree is in the range [0, 10^4]
Node values are typically 0 or 1, but can be any integer
An island is a maximal connected component of nodes with the same value
Two nodes are connected if they have a parent–child relationship"""

from collections import defaultdict
from typing import Optional

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def analyze_islands(root: Optional[TreeNode]):
    total_islands = 0
    island_sizes = []
    islands_by_value = defaultdict(list)
    
    def dfs(node, parent_val):
        if not node:
            return 0
        
        # If this node does not match the parent val, it does not belong in this island
        if node.val != parent_val:
            return 0
        
        size = 1
        size += dfs(node.left, node.val)
        size += dfs(node.right, node.val)
        return size
    
    def traverse(node, parent_val=None):
        nonlocal total_islands
        
        if not node:
            return
        
        # Start of a new island
        if node.val != parent_val:
            total_islands += 1
            
            size = dfs(node, node.val)
            island_sizes.append(size)
            islands_by_value[node.val].append(size)
        
        traverse(node.left, node.val)
        traverse(node.right, node.val)
    
    traverse(root)
    
    return {
        "total_islands": total_islands,
        "island_sizes": island_sizes,
        "islands_by_value": dict(islands_by_value)
    }

root = TreeNode(1)
root.left = TreeNode(1)
root.right = TreeNode(0)
root.left.left = TreeNode(1)
root.left.right = TreeNode(1)
root.right.right = TreeNode(0)
print(analyze_islands(root))


def delNodes(root: Optional[TreeNode], to_delete: list[int]):
    del_set = set(to_delete)
    forest = []
    
    def dfs(node, parent_deleted):
        if not node:
            return None
        
        node_deleted = node.val in del_set
        
        if parent_deleted and not node_deleted:
            forest.append(node)
        
        node.left = dfs(node.left, node_deleted)
        node.right = dfs(node.right, node_deleted)
        
        return None if node_deleted else node
    
    dfs(root, True)
    return forest