"""A company is planning to interview 2n people. Given the array costs where costs[i] = [aCosti, bCosti], the cost of flying the ith person to city a is aCosti, and the cost of flying the ith person to city b is bCosti.

Return the minimum cost to fly every person to a city such that exactly n people arrive in each city."""

def twoCitySchedCost(costs: list[list[int]]) -> int:
    n = len(costs) // 2
    
    # Everyone starts in city a
    total = 0
    diffs = []
    
    for a, b in costs:
        total += a
        diffs.append(b - a)
        
    # Cheapest people to move to city b first
    diffs.sort()
    
    print(total)
    print(diffs)
    
    for i in range(n):
        total += diffs[i]
    
    return total


costs = [[10,20],[30,200],[400,50],[30,20]]
print(twoCitySchedCost(costs))

# Check Mice and Cheese 