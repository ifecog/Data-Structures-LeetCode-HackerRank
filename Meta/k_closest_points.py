"""Given an array of points where points[i] = [xi, yi] represents a point on the X-Y plane and an integer k, return the k closest points to the origin (0, 0). The distance between two points is the Euclidean distance (sqrt(x1^2 + y1^2)). You may return the answer in any order."""

import heapq

def kClosest(points, k):
    # Build a min-heap of (square of the distance, point)
    heap = [(x*x + y*y, [x, y]) for x, y in points]
    heapq.heapify(heap)
    
    # Extract k smallest
    result = [heapq.heappop(heap)[1] for _ in range(k)]
    
    return result


# Example usage
print(kClosest([[3,3],[5,-1],[-2,4]], 2)) 
