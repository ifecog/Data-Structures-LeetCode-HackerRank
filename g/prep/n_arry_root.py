"""You are given all the nodes of an N-ary tree as an array of Node objects, where each node has a unique value. Return the root of the N-ary tree."""
from typing import Optional

class Node:
    def __init__(self, val: Optional[int] = None, children: Optional[list['Node']] = None):
        self.val = val
        self.children = children if children is not None else []
        
def findRoot(tree: list['Node']) -> 'Node':
    value_sum = 0
    
    for node in tree:
        # Add node value
        value_sum += node.val
        
        # Subtract all children value 
        for child in node.children:
            value_sum -= child.val
    
    # The root is the only node whose value wasn't subtracted
    for node in tree:
        if node.val == value_sum:
            return node
        

# Example Usage:
# Let's create a sample tree:
#       1
#     / | \
#    3  2  4
#   / \
#  5   6

def create_tree():
    # Create nodes
    node1 = Node(1)
    node2 = Node(2)
    node3 = Node(3)
    node4 = Node(4)
    node5 = Node(5)
    node6 = Node(6)
    
    # Build relationships
    node1.children = [node3, node2, node4]
    node3.children = [node5, node6]
    
    # Return tree nodes in random order (not necessarily starting with root)
    return [node6, node3, node5, node2, node4, node1]  # Root (node1) is last

# Get the tree in random order
tree_nodes = create_tree()

# Find the root
root = findRoot(tree_nodes)

print(f"Root value: {root.val}")