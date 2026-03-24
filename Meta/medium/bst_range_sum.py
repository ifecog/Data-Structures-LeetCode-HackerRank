"""Given the root node of a binary search tree and two integers low and high, return the sum of values of all nodes with a value in the inclusive range [low, high]."""

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def rangeSumBST(root, low, high):
    queue = [root]
    total = 0
    
    while queue:
        node = queue.pop(0)
        if not node:
            continue
        
        if low <= node.val <= high:
            total += node.val
        
        if node.val > low:
            queue.append(node.left)
        if node.val < high:
            queue.append(node.right)
    
    return total


root = TreeNode(10)
root.left = TreeNode(5)
root.right = TreeNode(15)
root.left.left = TreeNode(3)
root.left.right = TreeNode(7)
root.right.right = TreeNode(18)

result = rangeSumBST(root, 7, 15)
print(result) 