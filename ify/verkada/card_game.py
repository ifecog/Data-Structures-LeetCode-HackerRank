"""You are given a deck of cards represented by a string array cards, and each card displays two lowercase letters.

You are also given a letter x. You play a game with the following rules:

Start with 0 points.
On each turn, you must find two compatible cards from the deck that both contain the letter x in any position.
Remove the pair of cards and earn 1 point.
The game ends when you can no longer find a pair of compatible cards.
Return the maximum number of points you can gain with optimal play.

Two cards are compatible if the strings differ in exactly 1 position."""

from collections import defaultdict, deque

def maxPoints(cards, x):
    # Filter cards that contain x
    filtered = [card for card in cards if x in card]
    
    # Build graph: cards are nodes, edges connect cards with Hamming distance 1
    graph = defaultdict(list)
    n = len(filtered)
    
    for i in range(n):
        for j in range(i + 1, n):
            if hamming_distance(filtered[i], filtered[j]) == 1:
                graph[i].append(j)
                graph[j].append(i)
    
    # Improved greedy matching: prioritize nodes with fewer connections first
    # This helps avoid blocking better matching opportunities
    matched = set()
    points = 0
    
    # Create list of (degree, node_index) and sort by degree (ascending)
    node_degrees = [(len(graph[i]), i) for i in range(n)]
    node_degrees.sort()
    
    # Try to match nodes starting with those that have fewer connections
    for _, i in node_degrees:
        if i not in matched:
            # Among unmatched neighbors, prefer those with fewer remaining connections
            unmatched_neighbors = [j for j in graph[i] if j not in matched]
            if unmatched_neighbors:
                # Choose neighbor with minimum remaining degree
                neighbor_degrees = [(len([k for k in graph[j] if k not in matched]), j) 
                                  for j in unmatched_neighbors]
                neighbor_degrees.sort()
                _, best_neighbor = neighbor_degrees[0]
                
                matched.add(i)
                matched.add(best_neighbor)
                points += 1
    
    return points

def hamming_distance(s1, s2):
    return sum(1 for a, b in zip(s1, s2) if a != b)

# Example usage
cards = ["aa","ab","ba","ac"]
x = "a"
print(maxPoints(cards, x))  
