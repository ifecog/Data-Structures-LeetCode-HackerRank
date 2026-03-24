"""Given a binary tree, return the vertical order traversal of its nodes values.

For each node at position (X, Y), its left and right children respectively will be at positions (X-1, Y-1) and (X+1, Y-1).

Running a vertical line from X = -infinity to X = +infinity, whenever the vertical line touches some nodes, we report the values of the nodes in order from top to bottom (decreasing Y coordinates).

If two nodes have the same position, then the value of the node that is reported first is the value that is smaller.

Return an list of non-empty reports in order of X coordinate.  Every report will have a list of values of nodes."""
from collections import defaultdict, deque

class TreeNode:
    def __init__(self, val=0):
        self.val = val
        self.left = None
        self.right = None
        
        
def verticalOrderTraversal(root):
    if not root:
        return []
    
    min_col = max_col = 0
    queue = deque([(root, 0)]) # (node, col)
    res = defaultdict(list)    
    
    while queue:
        node, col = queue.popleft()
        res[col].append(node.val)
        
        min_col = min(min_col, col)
        max_col = max(max_col, col)
        
        if node.left:
            queue.append((node.left, col - 1))
        if node.right:
            queue.append((node.right, col + 1))
        
    return [res[c] for c in range(min_col, max_col + 1)]


# Example usage:
# Build the tree: [3,9,20,null,null,15,7]
#     3
#    / \
#   9  20
#      / \
#     15  7

root = TreeNode(3)
root.left = TreeNode(9)
root.right = TreeNode(20)
root.right.left = TreeNode(15)
root.right.right = TreeNode(7)

result = verticalOrderTraversal(root)
print("Vertical order:", result)