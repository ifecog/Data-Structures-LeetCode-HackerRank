"""You are given a Directed Acyclic Graph (DAG) with n nodes labeled from 0 to n - 1, represented by a 2D array edges, where edges[i] = [ui, vi] indicates a directed edge from node ui to vi. Each node has an associated score given in an array score, where score[i] represents the score of node i.

You must process the nodes in a valid topological order. Each node is assigned a 1-based position in the processing order.

The profit is calculated by summing up the product of each node's score and its position in the ordering.

Return the maximum possible profit achievable with an optimal topological order.

A topological order of a DAG is a linear ordering of its nodes such that for every directed edge u → v, node u comes before v in the ordering."""

from collections import defaultdict
from heapq import heappush, heappop


def maxProfit(n: int, edges: list[list[int]], score: list[int]) -> int:

    # -----------------------------------------
    # STEP 1: Build graph + indegree
    # -----------------------------------------
    graph = defaultdict(list)

    # indegree[i] =
    # number of incoming edges to node i
    indegree = [0] * n

    for u, v in edges:
        graph[u].append(v)
        indegree[v] += 1

    # -----------------------------------------
    # STEP 2:
    # Add all nodes with indegree 0
    #
    # We use a MIN HEAP by score
    #
    # Why?
    # We want smaller scores EARLIER
    # and larger scores LATER
    # -----------------------------------------
    heap = []

    for node in range(n):
        if indegree[node] == 0:
            heappush(heap, (score[node], node))

    # Current position in topological ordering
    position = 1

    profit = 0

    # -----------------------------------------
    # STEP 3: Topological sorting
    # -----------------------------------------
    while heap:

        # Get smallest available score
        curr_score, node = heappop(heap)

        # Assign current position
        profit += curr_score * position

        # Move to next position
        position += 1

        # Remove outgoing edges
        for nei in graph[node]:

            indegree[nei] -= 1

            # If neighbor becomes available
            if indegree[nei] == 0:
                heappush(heap, (score[nei], nei))

    return profit


n = 3
edges = [[0,1],[0,2]]
score = [1,6,3]
print(maxProfit(n, edges, score))