"""433. Minimum Genetic Mutation
Medium
Topics
premium lock iconCompanies

A gene string can be represented by an 8-character long string, with choices from 'A', 'C', 'G', and 'T'.

Suppose we need to investigate a mutation from a gene string startGene to a gene string endGene where one mutation is defined as one single character changed in the gene string.

    For example, "AACCGGTT" --> "AACCGGTA" is one mutation.

There is also a gene bank bank that records all the valid gene mutations. A gene must be in bank to make it a valid gene string.

Given the two gene strings startGene and endGene and the gene bank bank, return the minimum number of mutations needed to mutate from startGene to endGene. If there is no such a mutation, return -1.

Note that the starting point is assumed to be valid, so it might not be included in the bank."""

from collections import defaultdict, deque


def minMutations(startGene, endGene, bank):
    choices = ['A', 'C', 'G', 'T']
    
    gene_set = set(bank)
    if endGene not in gene_set:
        return -1
    
    queue = deque([(startGene, 0)])
    visited = set([startGene])
    
    while queue:
        gene, mutations = queue.popleft()
        if gene == endGene:
            return mutations
        
        for i in range(len(gene)):
            for ch in choices:
                if ch == gene[i]:
                    continue
                
                mutated = gene[:i] + ch + gene[i+1:]
                
                if mutated in gene_set and mutated not in visited:
                    visited.add(mutated)
                    queue.append((mutated, mutations + 1))
                    
    return -1


# Example usage
startGene = "AACCGGTT"
endGene = "AACCGGTA"
bank = ["AACCGGTA"]
print(minMutations(startGene, endGene, bank))                