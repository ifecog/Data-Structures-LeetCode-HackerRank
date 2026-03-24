"""You are given a list of airline tickets where tickets[i] = [fromi, toi] represent the departure and the arrival airports of one flight. Reconstruct the itinerary in order and return it.

All of the tickets belong to a man who departs from "JFK", thus, the itinerary must begin with "JFK". If there are multiple valid itineraries, you should return the itinerary that has the smallest lexical order when read as a single string.

    For example, the itinerary ["JFK", "LGA"] has a smaller lexical order than ["JFK", "LGB"].

You may assume all tickets form at least one valid itinerary. You must use all the tickets once and only once."""

from collections import defaultdict
import heapq

def findItenary(tickets: list[list[str]]):
    graph = defaultdict(list)
    
    # Build a graph: use a min-heap so smallest lexical is chosen first
    for src, dst in tickets:
        heapq.heappush(graph[src], dst)
    
    print(graph.items())
        
    route = []
    
    def dfs(airport):
        # Visit all destinations from current airport
        while graph[airport]:
            next_dest = heapq.heappop(graph[airport])
            dfs(next_dest)
        route.append(airport)
        
    dfs('JFK')
    return route[::-1]

# Example usage
tickets = [["MUC","LHR"],["JFK","MUC"],["SFO","SJC"],["LHR","SFO"]]
print(findItenary(tickets))