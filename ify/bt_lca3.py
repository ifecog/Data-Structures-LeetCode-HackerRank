"""Given two nodes of a binary tree p and q, return their lowest common ancestor (LCA)."""

class Node:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None
        self.parent = None
        
def lowestCommonAncestor(p, q):
    ancestors = set()
    
    while p:
        ancestors.add(p)
        p = p.parent
        
    while q:
        if q in ancestors:
            return q
        q = q.parent
    
    return None

a = Node('A')
b = Node('B')
c = Node('C')
d = Node('D')

a.left = b
a.right = c
b.left = d

b.parent = a
c.parent = a
d.parent = b

lca = lowestCommonAncestor(d, c)
print(lca.val)  # Output: A
