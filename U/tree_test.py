from collections import deque, Counter
import heapq

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
        

def reverse_odd_levels(root):
    if not root:
        return
    
    queue = deque([root])
    level = 0
    
    while queue:
        level_size = len(queue)
        level_nodes = list(queue)
        
        for _ in range(level_size):
            node = queue.popleft()
            
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
                
        if level % 2 == 1:
            left, right = 0, len(level_nodes) - 1
            
            while left < right:
                level_nodes[left].val, level_nodes[right].val = level_nodes[right].val, level_nodes[left.val]
                
                left += 1
                right -= 1
        
        level += 1 
        
    return root
