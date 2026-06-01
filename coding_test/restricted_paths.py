"""There is an undirected weighted connected graph. You are given a positive integer n which denotes that the graph has n nodes labeled from 1 to n, and an array edges where each edges[i] = [ui, vi, weighti] denotes that there is an edge between nodes ui and vi with weight equal to weighti.

A path from node start to node end is a sequence of nodes [z0, z1, z2, ..., zk] such that z0 = start and zk = end and there is an edge between zi and zi+1 where 0 <= i <= k-1.

The distance of a path is the sum of the weights on the edges of the path. Let distanceToLastNode(x) denote the shortest distance of a path between node n and node x. A restricted path is a path that also satisfies that distanceToLastNode(zi) > distanceToLastNode(zi+1) where 0 <= i <= k-1.

Return the number of restricted paths from node 1 to node n. Since that number may be too large, return it modulo 109 + 7."""

from collections import defaultdict
from heapq import heappush, heappop
from functools import lru_cache


# dist[x] = shortest distance from node x -> node n

def countRestrictedPaths(n: int, edges: list[list[int]]) -> int:
    MOD = 10**9 + 7

    # ---------------------------------------------------
    # STEP 1: Build adjacency list
    #
    # graph[u] = [(neighbor, weight), ...]
    # ---------------------------------------------------
    graph = defaultdict(list)

    for u, v, w in edges:
        graph[u].append((v, w))
        graph[v].append((u, w))   # undirected graph

    # ---------------------------------------------------
    # STEP 2: Dijkstra from node n
    #
    # We compute:
    # dist[x] = shortest distance from x -> n
    #
    # Why from n?
    # Because the restricted condition depends on
    # distanceToLastNode(x)
    # ---------------------------------------------------
    dist = [float("inf")] * (n + 1)

    # distance from n -> n = 0
    dist[n] = 0

    # min heap => (distance, node)
    heap = [(0, n)]

    while heap:
        d, node = heappop(heap)

        # Ignore stale heap entries
        #
        # Example:
        # Maybe we already found a shorter path earlier
        #
        if d > dist[node]:
            continue

        # Try all neighbors
        for nei, w in graph[node]:

            # distance to neighbor through current node
            new_d = d + w

            # Found shorter path?
            if new_d < dist[nei]:

                # update shortest distance
                dist[nei] = new_d

                # push updated distance
                heappush(heap, (new_d, nei))

    # ---------------------------------------------------
    # At this point:
    #
    # dist[x] tells us how close x is to node n
    #
    # Restricted path rule:
    #
    # dist[curr] > dist[next]
    #
    # Meaning:
    # every step MUST get closer to node n
    # ---------------------------------------------------

    # ---------------------------------------------------
    # STEP 3: DFS + Memoization
    #
    # dfs(node) =
    # number of restricted paths from node -> n
    # ---------------------------------------------------
    @lru_cache(None)
    def dfs(node):

        # Reached destination
        if node == n:
            return 1

        ways = 0

        # Explore neighbors
        for nei, _ in graph[node]:

            # Only move if distance decreases
            #
            # This enforces "restricted"
            #
            if dist[node] > dist[nei]:

                ways += dfs(nei)
                ways %= MOD

        return ways

    # Start from node 1
    return dfs(1)


# ---------------------------------------------------
# Example
# ---------------------------------------------------

n = 5

edges = [
    [1,2,3],
    [1,3,3],
    [2,3,1],
    [1,4,2],
    [5,2,2],
    [3,5,1],
    [5,4,10]
]

print(countRestrictedPaths(n, edges))