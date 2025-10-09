"""implement the boundary view of an N-ary tree"""

class NAryTreeNode:
    def __init__(self, val=0, children=None):
        self.val = val
        self.children = children if children else []
        
def isLeaf(node):
    return not node.children

def addLeftBoundary(node, result):
    while node:
        if not isLeaf(node):
            result.append(node.val)
        node = node.children[0] if node.children else None # First child

def addLeaves(node, result):
    if not node:
        return
    
    if isLeaf(node):
        result.append(node.val)
        return
    
    for child in node.children:
        addLeaves(child, result)

def addRightBoundary(node, result):
    stack = []
    while node:
        if not isLeaf(node):
            stack.append(node.val)
        node = node.children[-1] if node.children else None # Last child
    
    while stack:
        result.append(stack.pop())

def boundaryOfNAryTree(root):
    if not root:
        return []
    
    result = []
    
    if not isLeaf(root):
        result.append(root.val)
    
    # Left boundary
    if root.children:
        addLeftBoundary(root.children[0], result)
    
    # Leaves
    for child in root.children:
        addLeaves(child, result)
    
    # Right boundaries
    if len(root.children) > 1:
        addRightBoundary(root.children[-1], result)
    
    return result

# Example usage
#           1
#      /    |    \
#     2     3     4
#    / \         / \
#   5   6       7   8

root = NAryTreeNode(1, [
        NAryTreeNode(2, [NAryTreeNode(5), NAryTreeNode(6)]),
        NAryTreeNode(3),
        NAryTreeNode(4, [NAryTreeNode(7), NAryTreeNode(8)])
])

print("Boundary of N-ary Tree:", boundaryOfNAryTree(root))