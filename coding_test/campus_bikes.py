"""On a campus represented as a 2D grid, there are N workers and M bikes, with N <= M. Each worker and bike is a 2D coordinate on this grid.

Our goal is to assign a bike to each worker. Among the available bikes and workers, we choose the (worker, bike) pair with the shortest Manhattan distance between each other, and assign the bike to that worker. (If there are multiple (worker, bike) pairs with the same shortest Manhattan distance, we choose the pair with the smallest worker index; if there are multiple ways to do that, we choose the pair with the smallest bike index). We repeat this process until there are no available workers.

The Manhattan distance between two points p1 and p2 is Manhattan(p1, p2) = |p1.x - p2.x| + |p1.y - p2.y|.

Return a vector ans of length N, where ans[i] is the index (0-indexed) of the bike that the i-th worker is assigned to."""

def assignBikes(workers, bikes):
    pairs = []
    
    # Build all pairs
    for i, (wx, wy) in enumerate(workers):
        for j, (bx, by) in enumerate(bikes):
            dist = abs(wx - bx) + abs(wy - by)
            pairs.append((dist, i, j))
    
    pairs.sort()
    
    res = [-1] * len(workers)
    used_bikes = set()
    
    for dist, w, b in pairs:
        if res[w] == -1 and b not in used_bikes:
            res[w] = b
            used_bikes.add(b)
    
    return res

workers = [[0,0],[2,1]]
bikes = [[1,2],[3,3]]
print(assignBikes(workers, bikes))