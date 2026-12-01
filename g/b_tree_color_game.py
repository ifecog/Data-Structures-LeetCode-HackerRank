"""Two players play a turn based game on a binary tree. We are given the root of this binary tree, and the number of nodes n in the tree. n is odd, and each node has a distinct value from 1 to n.

Initially, the first player names a value x with 1 <= x <= n, and the second player names a value y with 1 <= y <= n and y != x. The first player colors the node with value x red, and the second player colors the node with value y blue.

Then, the players take turns starting with the first player. In each turn, that player chooses a node of their color (red if player 1, blue if player 2) and colors an uncolored neighbor of the chosen node (either the left child, right child, or parent of the chosen node.)

If (and only if) a player cannot choose such a node in this way, they must pass their turn. If both players pass their turn, the game ends, and the winner is the player that colored more nodes.

You are the second player. If it is possible to choose such a y to ensure you win the game, return true. If it is not possible, return false."""
class TreeNode:
    def __init__(self, val=0):
        self.val = val
        self.left = self.right = None

def btreeGameWinningMove(root: TreeNode | None, n: int, x: int) -> bool:
    left_size = right_size = 0
    
    def dfs(node): # Compute subtree sizes
        nonlocal left_size, right_size

        if not node:
            return 0
        
        left = dfs(node.left)
        right = dfs(node.right)
        
        if node.val == x:
            left_size = left
            right_size = right
        
        return left + right + 1
    
    dfs(root)
    
    # Three regions:
    # 1. Left subtree of x
    # 2. Right subtree of x
    # 3. Everything else (parent region)
    parent_size = n - 1 - left_size - right_size
    
    # Check if any region has > n/2 nodes
    return max(left_size, right_size, parent_size) > n // 2


# Example Tree:
#        1
#       / \
#      2   3
#     / \ / \
#    4  5 6  7
#   / \ / \
#  8  9 10 11
# 
# n = 11
# x = 3

root = TreeNode(1)
root.left = TreeNode(2)
root.right = TreeNode(3)
root.left.left = TreeNode(4)
root.left.right = TreeNode(5)
root.right.left = TreeNode(6)
root.right.right = TreeNode(7)
root.left.left.left = TreeNode(8)
root.left.left.right = TreeNode(9)
root.left.right.left = TreeNode(10)
root.left.right.right = TreeNode(11)

n = 11
x = 3
print(btreeGameWinningMove(root, n, x))  # True

# For x=3:
# Left subtree of 3: node 6 (size 1)
# Right subtree of 3: node 7 (size 1)
# Parent region: everything else (size 11-1-1-1 = 8)
# 8 > 11/2 (5.5) → True!