"""You have some number of sticks with positive integer lengths. These lengths are given as an array sticks, where sticks[i] is the length of the ith stick.

You can connect any two sticks of lengths x and y into one stick by paying a cost of x + y. You must connect all the sticks until there is only one stick remaining.

Return the minimum cost of connecting all the given sticks into one stick in this way."""

import heapq


def connectSticks(sticks: list[int]) -> int:
    if len(sticks) <= 1:
        return 0
    
    heapq.heapify(sticks)
    total_cost = 0
    print(sticks)
    
    while len(sticks) > 1:
        # Get 2 smallest sticks
        first = heapq.heappop(sticks)
        second = heapq.heappop(sticks)
        
        # Connect them
        cost = first + second
        total_cost += cost
        
        # Put the newstick back into the heap
        heapq.heappush(sticks, cost)

    return total_cost

sticks = [2,4,3]
print(connectSticks(sticks))

