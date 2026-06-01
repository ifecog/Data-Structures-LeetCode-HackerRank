"""Check whether the original sequence org can be uniquely reconstructed from the sequences in seqs. The org sequence is a permutation of the integers from 1 to n, with 1 ≤ n ≤ 104. Reconstruction means building a shortest common supersequence of the sequences in seqs (i.e., a shortest sequence so that all sequences in seqs are subsequences of it). Determine whether there is only one sequence that can be reconstructed from seqs and it is the org sequence."""

from collections import defaultdict, deque

def sequenceReconstruction(org, seqs):
    if not seqs:
        return False
    
    graph = defaultdict(set)
    in_degree = defaultdict(int)
    nodes = set()
    
    # Build Graph
    for seq in seqs:
        for num in seq:
            nodes.add(num)
            
        for i in range(len(seq) - 1):
            u, v = seq[i], seq[i + 1]
            
            # Avoid duplicate edges
            if v not in graph[u]:
                graph[u].add(v)
                in_degree[v] += 1
    
    # Ensure all nodes exist
    if nodes != set(org):
        return False
    
    queue = deque([num for num in org if in_degree[num] == 0])
    idx = 0
    
    while queue:
        # Must be unique
        if len(queue) > 1:
            return False
        
        node = queue.popleft()
        
        # Must match org
        if org[idx] != node:
            return False
        
        idx += 1
        
        for neigh in graph[node]:
            in_degree[neigh] -= 1
            if in_degree[neigh] == 0:
                queue.append(neigh)
    
    return idx == len(org)
    
        
org = [4,1,5,2,6,3]
seqs = [[5,2,6,3],[4,1,5,2]]
print((sequenceReconstruction(org, seqs)))