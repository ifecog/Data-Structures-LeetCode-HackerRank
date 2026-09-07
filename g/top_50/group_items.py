"""Given a collection of items with multiple attributes (like tags or properties), group together items that share at least one common attribute."""

from collections import defaultdict


def groupItems(items):
    n = len(items)
    
    parent = list(range(n))
    rank = [0] * n
    
    def find(u):
        if parent[u] != u:
            parent[u] = find(parent[u])
        return parent[u]
    
    def union(u, v):
        pu, pv = find(u), find(v)
        if pu == pv:
            return
        
        if rank[pu] < rank[pv]:
            parent[pu] = pv
        elif rank[pu] > rank[pv]:
            parent[pv] = pu
        else:
            parent[pv] = pu
            rank[pu] += 1
            
    attribute_owner = {} # attribute -> i
    
    for i, item in enumerate(items):
        for attribute in item["tags"]:
            if attribute in attribute_owner:
                union(i, attribute_owner[attribute])
            else:
                attribute_owner[attribute] = i
    
    groups = defaultdict(list)
    for i, item in enumerate(items):
        root = find(i)
        groups[root].append(item["id"])
        
    return list(groups.values())
            

items = [
    {"id": "A", "tags": ["red", "large"]},
    {"id": "B", "tags": ["large", "metal"]},
    {"id": "C", "tags": ["wood"]},
    {"id": "D", "tags": ["metal"]},
    {"id": "E", "tags": ["glass"]},
]

print(groupItems(items))