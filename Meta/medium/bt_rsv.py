from typing import Optional
from collections import deque

class TreeNode:
    def __init__(self, val=0, left=None,  right=None):
        self.val = val
        self.left = left
        self.right = right
        
def zzag(root: Optional[TreeNode]) -> list[int]:
    if not root:
        return []
    
    queue = deque([root])
    level = 0
    res = []
    
    while queue:
        level_length = len(queue)
        first_val = None
        last_val = None
        
        for i in range(level_length):
            node = queue.popleft()
            
            if i == 0:
                first_val = node.val
            if i == level_length - 1:
                last_val = node.val
            
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
            
        if level % 2 == 0:
            res.append(last_val)
        else:
            res.append(first_val)
        
        level += 1
    
    return res
    
    
def rsv(root: Optional[TreeNode]) -> list[int]:
    if not root:
        return []
    
    queue = deque([root])
    res = []
    
    while queue:
        level_length = len(queue)
        
        for i in range(level_length):
            node = queue.popleft()
            
            if i == level_length - 1:
                res.append(node.val)
            
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
    
    return res
    

root = TreeNode(1)
root.left = TreeNode(2)
root.right = TreeNode(3)
root.left.right = TreeNode(4)
root.right.right = TreeNode(5)

print(zzag(root))