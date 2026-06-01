"""You are given a Directed Acyclic Graph (DAG) with n nodes labeled from 0 to n - 1, represented by a 2D array edges, where edges[i] = [ui, vi] indicates a directed edge from node ui to vi. Each node has an associated score given in an array score, where score[i] represents the score of node i.

You must process the nodes in a valid topological order. Each node is assigned a 1-based position in the processing order.

The profit is calculated by summing up the product of each node's score and its position in the ordering.

Return the maximum possible profit achievable with an optimal topological order.

A topological order of a DAG is a linear ordering of its nodes such that for every directed edge u → v, node u comes before v in the ordering."""

from collections import defaultdict
from heapq import heappush, heappop

def maxProfit(n: int, edges: list[list[int]], score: list[int]) -> int:
    graph = defaultdict(list)
    indegree = [0] * n

    for u, v in edges:
        graph[u].append(v)
        indegree[v] += 1

    # Compute subtree score sum for each node via reverse topological sort
    # subtree_sum[u] = score[u] + sum of subtree_sum of all descendants
    reverse_graph = defaultdict(list)
    for u, v in edges:
        reverse_graph[v].append(u)

    # Topo sort to compute subtree sums bottom-up
    # Process nodes in reverse topological order (sinks first)
    outdegree = [0] * n
    for u in graph:
        outdegree[u] = len(graph[u])

    subtree_sum = score[:]
    sink_queue = []

    for node in range(n):
        if outdegree[node] == 0:
            sink_queue.append(node)

    visited = [False] * n
    queue = list(sink_queue)

    while queue:
        node = queue.pop()
        visited[node] = True
        for parent in reverse_graph[node]:
            subtree_sum[parent] += subtree_sum[node]
            outdegree[parent] -= 1
            if outdegree[parent] == 0:
                queue.append(parent)

    # Now run Kahn's with MAX heap on subtree_sum
    heap = []
    for node in range(n):
        if indegree[node] == 0:
            heappush(heap, (-subtree_sum[node], node))

    position = 1
    profit = 0

    while heap:
        neg_s, node = heappop(heap)
        profit += score[node] * position
        position += 1

        for nei in graph[node]:
            indegree[nei] -= 1
            if indegree[nei] == 0:
                heappush(heap, (-subtree_sum[nei], nei))

    return profit


n = 5
edges = [[1,2],[0,3],[1,4],[2,3],[1,3]]
score = [50913,47946,97391,27488,69147]
print(maxProfit(n, edges, score))