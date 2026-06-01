"""There is a group of n people labeled from 0 to n - 1 where each person has a different amount of money and a different level of quietness.

You are given an array richer where richer[i] = [ai, bi] indicates that ai has more money than bi and an integer array quiet where quiet[i] is the quietness of the ith person. All the given data in richer are logically correct (i.e., the data will not lead you to a situation where x is richer than y and y is richer than x at the same time).

Return an integer array answer where answer[x] = y if y is the least quiet person (that is, the person y with the smallest value of quiet[y]) among all people who definitely have equal to or more money than the person x."""

from collections import defaultdict

def loudAndRich(richer, quiet):
    n = len(quiet)
    
    # Build graph: x -> richer people
    graph = defaultdict(list)
    for a, b in richer:
        graph[b].append(a)
        
    # ans[i] is the quietest person richer than or equal to i
    ans = [-1] * n
    
    def dfs(x):
        if ans[x] != -1:
            return ans[x]
        
        # Start with self
        ans[x] = x
        
        # Explore richer people
        for neigh in graph[x]:
            candidate = dfs(neigh)
            
            if quiet[candidate] < quiet[ans[x]]:
                ans[x] = candidate
        
        return ans[x]
    
    for i in range(n):
        dfs(i)
    
    return ans


richer = [[1,0],[2,1],[3,1],[3,7],[4,3],[5,3],[6,3]]
quiet = [3,2,5,4,6,1,7,0]
print(loudAndRich(richer, quiet))