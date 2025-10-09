"""Given two nodes of a binary tree p and q, return their lowest common ancestor (LCA)."""

class Node:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None
        self.parent = None
        
def lowestCommonAncestor(p, q):
    ancestors = set()
    
    # 1. Traverse from p to root storing all ancestors
    while p:
        ancestors.add(p)
        p = p.parent
        
    # 2. Traverse from q to root. First match in set is LCA
    while q:
        if q in ancestors:
            return q
        q = q.parent
        
    return None



# Let's say we have a tree:
#     A
#    / \
#   B   C
#  /
# D

# Then:
# D.parent = B
# B.parent = A
# C.parent = A

# LCA of D and C is A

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
