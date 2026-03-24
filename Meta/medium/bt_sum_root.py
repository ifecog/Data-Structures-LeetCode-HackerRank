"""You are given the root of a binary tree containing digits from 0 to 9 only.

Each root-to-leaf path in the tree represents a number.

For example, the root-to-leaf path 1 -> 2 -> 3 represents the number 123.
Return the total sum of all root-to-leaf numbers. Test cases are generated so that the answer will fit in a 32-bit integer.

A leaf node is a node with no children.

 """
 
class TreeNode:
    def __init__(self, val=0, left=None,  right=None):
        self.val = val
        self.left = left
        self.right = right

def sumNumbers(root):
    def dfs(node, curr_num):
        if not node:
            return 0
        
        # Build the number so far
        curr_num = curr_num * 10 + node.val
        
        # If its a leaf, return the number
        if not node.left and not node.right:
            return curr_num 
        
        return dfs(node.left, curr_num) + dfs(node.right, curr_num)
    
    return dfs(root, 0)


root = TreeNode(1)
root.left = TreeNode(2)
root.right = TreeNode(3)
print(sumNumbers(root))