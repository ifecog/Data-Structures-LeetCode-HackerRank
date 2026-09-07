"""You are given n cities and a distance matrix dist where dist[i][j] represents the distance from city i to city j. Find the shortest possible route that visits every city exactly once and returns to the starting city.
Return the minimum total distance of such a route."""

from functools import lru_cache

def tsp(dist: list[list[int]]) -> int:
    n = len(dist)
    all_cities = frozenset(range(n))
    
    @lru_cache(None)
    def visit(visited: frozenset, pos: int) -> int:
        if visited == all_cities:
            return dist[pos][0] # return to start
        
        best = float("inf")
        
        for nxt in range(n):
            if nxt not in visited:
                new_visited = visited | {nxt}
                cost = dist[pos][nxt] + visit(new_visited, nxt)
                best = min(best, cost)
        
        return best
    
    return visit(frozenset({0}), 0)


dist = [
  [0, 10, 15, 20],
  [10, 0, 35, 25],
  [15, 35, 0, 30],
  [20, 25, 30, 0]
]
print(tsp(dist))
# Output: 80
# Explanation: route 0 -> 1 -> 3 -> 2 -> 0 costs 10 + 25 + 30 + 15 = 80, which is optimal.