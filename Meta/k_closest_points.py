"""Given an array of points where points[i] = [xi, yi] represents a point on the X-Y plane and an integer k, return the k closest points to the origin (0, 0). The distance between two points is the Euclidean distance (sqrt(x1^2 + y1^2)). You may return the answer in any order."""

import heapq


def kClosest(points, k):
    # Build a min-heap of (square of the distance, point)
    heap = [(x*x + y*y, [x, y]) for x, y in points]
    heapq.heapify(heap)
    # Extract k smallest
    return [heapq.heappop(heap)[1] for _ in range(k)]
    

# Example usage
print(kClosest([[3,3],[5,-1],[-2,4]], 2)) 


"""
Follow-Up: K Closest Points to a Given Point
Problem Statement
Given an array of points where points[i] = [xi, yi] represents a point on the X-Y plane, an integer k, and a target point [tx, ty], return the k closest points to the target point (tx, ty).

The distance between two points is the Euclidean distance:

text
sqrt((x1 - tx)^2 + (y1 - ty)^2)
"""
from heapq import heapify, heappop


def kClosestToTarget(points: list[list[int]], k: int, target: list[int]) -> list[list[int]]:
    x0, y0 = target
    heap = [
        ((x-x0)**2 + (y-y0)**2, [x, y]) for x, y in points
    ]
    heapify(heap)
    return [heappop(heap)[1] for _ in range(k)]
    


points = [[3, 3], [5, -1], [-2, 4]]
k = 2
target = [1, 1]

# Distances:
# [3,3]: (3-1)^2 + (3-1)^2 = 4 + 4 = 8
# [5,-1]: (5-1)^2 + (-1-1)^2 = 16 + 4 = 20
# [-2,4]: (-2-1)^2 + (4-1)^2 = 9 + 9 = 18

# 2 closest: [3,3] (8) and [-2,4] (18)
# Expected output: [[3, 3], [-2, 4]]