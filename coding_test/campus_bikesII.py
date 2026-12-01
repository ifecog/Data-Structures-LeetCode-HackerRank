"""On a campus represented as a 2D grid, there are n workers and m bikes, with n <= m. Each worker and bike is a 2D coordinate on this grid.
Assign one unique bike to each worker so that the sum of the Manhattan distances between each worker and their assigned bike is minimized.
Return the minimum possible sum of Manhattan distances.
The Manhattan distance between two points p1 and p2 is |p1.x - p2.x| + |p1.y - p2.y|."""
from functools import cache


def assignBikes(workers, bikes):
    n, m = len(workers), len(bikes)
    
    def dist(i, j):
        return abs(workers[i][0] - bikes[j][0]) + abs(workers[i][1] - bikes[j][1])
    
    @cache
    def dfs(i, used_mask):
        if i == n:
            return 0
        
        res = float("inf")
        for j in range(m):
            if not (used_mask & (1 << j)): # is bike j aready used
                res = min(res, dist(i, j) + dfs(i + 1, used_mask | (1 << j))) # mark bike j as used
        
        return res
    
    return dfs(0, 0)


workers = [[0,0],[2,1]]
bikes = [[1,2],[3,3]]
print(assignBikes(workers, bikes))    




# def assignBikes(workers, bikes):
#     n, m = len(workers), len(bikes)
    
#     def dist(i, j):
#         return abs(workers[i][0] - bikes[j][0]) + abs(workers[i][1] - bikes[j][1])
    
#     @cache
#     def dfs(i, used):
#         if i == n:
#             return 0
        
#         used_set = set(used)
#         print(used_set)
#         res = float("inf")
        
#         for j in range(m):
#             if j not in used_set:
#                 new_used = tuple(sorted(used_set | {j}))
#                 res = min(res, dist(i, j) + dfs(i + 1, new_used))
        
#         return res
    
#     return dfs(0, ())