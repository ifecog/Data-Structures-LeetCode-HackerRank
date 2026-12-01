import unittest
from collections import defaultdict
from heapq import heappop, heappush

"""Imagine you are building a feature for Google Maps Kitchener to evaluate a network of shuttle routes between tech hubs. You are given a list of direct, one-way shuttle paths between buildings, where each path has a specific cost (in minutes).Part 1: Given a starting building A and a destination building B, write a function to find the absolute fastest route."""


def findFastestRouteWithTransfers(shuttle_paths, start_building, dest_building, max_transfers):
    if start_building == dest_building:
        return 0
    
    graph = defaultdict(list)
    for u, v, cost in shuttle_paths:
        graph[u].append((v, cost))
        
    # min heap state -> (cost, node, stops_used)
    min_heap = [(0, start_building, 0)]
    
    min_costs = {(start_building, 0): 0}
    
    while min_heap:
        current_cost, node, stops = heappop(min_heap)
        # print(transfers)
        
        if node == dest_building:
            return current_cost

        for next_node, next_cost in graph[node]:
            new_cost = current_cost + next_cost
            new_stops = stops + 1
            
            # Transfers are always equal to stops - 1 (for paths with >= 1 edge)
            actual_transfers = new_stops - 1
            
            if actual_transfers <= max_transfers:
                state = (next_node, actual_transfers)
                if new_cost < min_costs.get(state, float("inf")):
                    min_costs[state] = new_cost
                    heappush(min_heap, (new_cost, next_node, new_stops))
    
    return -1
    
paths = [
    ("A", "B", 10),
    ("A", "C", 15),
    ("B", "D", 12),
    ("C", "D", 5),
    ("D", "E", 3),
    ("C", "E", 20)
]

print(findFastestRouteWithTransfers(paths, "A", "E", 1))


def findFastestRoute(shuttle_paths, start_building, dest_building):
    if start_building == dest_building:
        return 0
    
    graph = defaultdict(list)
    for u, v, cost in shuttle_paths:
        graph[u].append((v, cost))
    
    # Dijkstra's Setup
    # min_heap stores tuples of: (cumulative_cost, current_node)
    min_heap = [(0, start_building)]

    # track the minimum cost to reach each building
    min_costs = {start_building: 0}    
    
    while min_heap:
        current_cost, node = heappop(min_heap)
        
        if node == dest_building:
            return current_cost
        
        if current_cost > min_costs.get(node, float("inf")):
            continue
        
        for next_node, next_cost in graph[node]:
            new_cost = current_cost + next_cost
            
            if new_cost < min_costs.get(next_node, float("inf")):
                min_costs[next_node] = new_cost
                heappush(min_heap, (new_cost, next_node))
    
    return -1    


paths = [
    ("A", "B", 10),
    ("A", "C", 15),
    ("B", "D", 12),
    ("C", "D", 5)
]
start = "A"
end = "D"
print(findFastestRoute(paths, start, end))

# class TestfindFastestRoute(unittest.TestCase):
#     def test_example_one(self):
#         paths = [
#             ("A", "B", 10),
#             ("A", "C", 15),
#             ("B", "D", 12),
#             ("C", "D", 5)
#         ]
#         start = "A"
#         end = "D"
#         self.assertEqual(findFastestRoute(paths, start, end), 20)
        
# if __name__ == "__main__":
#     unittest.main()