"""Given a binary tree with weighted edges, find the minimum cost to disconnect the root from all leaves by cutting edges. You can cut any edge on any root-to-leaf path."""

from typing import Optional

class TreeNode:
    def __init__(self, val=0, edge_weight=0):
        self.val = val
        self.edge_weight = edge_weight
        self.left = self.right = None

def minCutCost(root: Optional[TreeNode]):
    if not root:
        return 0
    
    memo = {}
    
    def dp(node):
        if node in memo:
            return memo[node]
        if not node.left and not node.right: # leaf node:
            return node.edge_weight
        
        children_cost = 0
        if node.left:
            children_cost += dp(node.left)
        if node.right:
            children_cost += dp(node.right)
        cost = min(children_cost, node.edge_weight)
        
        memo[node] = cost
        return cost
    
    total = 0
    
    if root.left:
        total += dp(root.left)
    if root.right:
        total += dp(root.right)
    
    return total


# Example 2: 
#        1
#       / \
#   (5)/   \(3)
#      2    4
#     / \    \
# (2)/   \(4) \ (1)
#    3     5   6 (leaf)
#    (leaf)

root = TreeNode(1)
root.left = TreeNode(2, edge_weight=5)
root.right = TreeNode(4, edge_weight=3)
root.left.left = TreeNode(3, edge_weight=2)
root.left.right = TreeNode(5, edge_weight=4)
root.right.right = TreeNode(6, edge_weight=1)

# At node 2: children_cost = dp(3)+dp(5) = 2+4=6, edge_weight=5 → min=5
# At node 4: children_cost = dp(6)=1, edge_weight=3 → min=1
# At root: total = dp(2)+dp(4) = 5+1 = 6
print(minCutCost(root))  # Output: 6