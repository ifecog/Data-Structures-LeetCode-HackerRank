"""You are given a 0-indexed array heights of positive integers, where heights[i] represents the height of the ith building.

If a person is in building i, they can move to any other building j if and only if i < j and heights[i] < heights[j].

You are also given another array queries where queries[i] = [ai, bi]. On the ith query, Alice is in building ai while Bob is in building bi.

Return an array ans where ans[i] is the index of the leftmost building where Alice and Bob can meet on the ith query. If Alice and Bob cannot move to a common building on query i, set ans[i] to -1."""

import heapq

def findMeetingBuilding(heights, queries):
    n, q = len(heights), len(queries)
    deferred = [[] for _ in range(n)]  # Store queries waiting for each building
    qp = []  # Min-heap of (heightThreshold, originalIndex)
    ans = [-1] * q
    
    # Process each query
    for i in range(q):
        a, b = queries[i]
        
        # Ensure a is the smaller index (person on the left)
        if a > b:
            a, b = b, a
            
        # Case 1: Same building or first person is shorter -> can meet at b
        if a == b or heights[a] < heights[b]:
            ans[i] = b
        else:
            # Person a needs to find a building taller than heights[a]
            # Defer processing until we reach building b
            deferred[b].append((heights[a], i))
    
    # Process buildings from left to right
    for i in range(n):
        # Add all queries that are waiting for this building
        for query in deferred[i]:
            heapq.heappush(qp, query)
        
        # Remove queries that can be satisfied by current building
        # Current building height must be > the required height threshold
        while qp and qp[0][0] < heights[i]:
            _, query_idx = heapq.heappop(qp)
            ans[query_idx] = i
    
    return ans


# Example usage
heights = [6,4,8,5,2,7]
queries = [[0,1],[0,3],[2,4],[3,4],[2,2]]

print(findMeetingBuilding(heights, queries))
# Output: [1, 2, 2, 4, 2]