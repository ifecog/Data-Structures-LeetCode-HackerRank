"""Given the root of a binary tree with unique values and the values of two different nodes of the tree x and y, return true if the nodes corresponding to the values x and y in the tree are cousins, or false otherwise.

Two nodes of a binary tree are cousins if they have the same depth with different parents.

Note that in a binary tree, the root node is at the depth 0, and children of each depth k node are at the depth k + 1."""

from collections import deque


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
        
def isCousins(root: TreeNode, x, y):
    if not root:
        return False
    
    queue = deque([(root, None)]) # (node, parent)
    
    while queue:
        level_size = len(queue)
        x_parent = y_parent = None
        
        for _ in range(level_size):
            node, parent = queue.popleft()
            
            # Record thte parent when we find x or y
            if node.val == x:
                x_parent = parent
            if node.val == y:
                y_parent = parent
                
            # Push children to the queue
            if node.left:
                queue.append((node.left, node))
            if node.right:
                queue.append((node.right, node))
                
        # After processing the level
        if x_parent and y_parent:
            # Same depth, different parents
            return x_parent != y_parent
        
        # Found one but not the other at this depth
        if x_parent or y_parent:
            return False
        
    return False


# Example Tree:
#         1
#        / \
#       2   3
#        \   \
#         4   5

root = TreeNode(1)
root.left = TreeNode(2)
root.right = TreeNode(3)
root.left.right = TreeNode(4)
root.right.right = TreeNode(5)

print(isCousins(root, 4, 5))  # ✅ True (same depth, different parents)
print(isCousins(root, 2, 3))  # ❌ False (same depth but parents differ)
print(isCousins(root, 4, 3))  # ❌ False (different depth)