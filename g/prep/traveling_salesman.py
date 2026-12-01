"""You are given n cities and a distance matrix dist where dist[i][j] represents the distance from city i to city j. Find the shortest possible route that visits every city exactly once and returns to the starting city.
Return the minimum total distance of such a route."""

from functools import cache


def tsp(dist: list[list[int]]) -> int:
    n = len(dist)
    FULL_MASK = (1 << n) - 1
    
    @cache
    def dp(mask: int, pos: int) -> int:
        if mask == FULL_MASK:
            return dist[pos][0]
        
        best = float("inf")
        
        for nxt in range(n):
            if not (mask & (1 << nxt)):
                new_mask = mask | (1 << nxt)
                best = min(
                    best,
                    dist[pos][nxt] + dp(new_mask, nxt)
                )
        
        return best
    
    return dp(1, 0)



dist = [
  [0, 10, 15, 20],
  [10, 0, 35, 25],
  [15, 35, 0, 30],
  [20, 25, 30, 0]
]
print(tsp(dist))
# Output: 80
# Explanation: route 0 -> 1 -> 3 -> 2 -> 0 costs 10 + 25 + 30 + 15 = 80, which is optimal.



# def tsp(dist: list[list[int]]) -> int:
#     n = len(dist)
#     all_cities = frozenset(range(n))
    
#     @cache
#     def dp(visited: frozenset, pos: int) -> int:
#         if visited == all_cities:
#             return dist[pos][0]
        
#         best = float("inf")
        
#         for nxt in range(n):
#             if nxt not in visited:
#                 new_visited = visited | {nxt}
#                 best = min(best, dist[pos][nxt] + dp(new_visited, nxt))
        
#         return best
    
#     return dp(frozenset([]), 0)
# Check campus bikes