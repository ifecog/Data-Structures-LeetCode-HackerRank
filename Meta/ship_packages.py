"""A conveyor belt has packages that must be shipped from one port to another within days days.

The ith package on the conveyor belt has a weight of weights[i]. Each day, we load the ship with packages on the conveyor belt (in the order given by weights). We may not load more weight than the maximum weight capacity of the ship.

Return the least weight capacity of the ship that will result in all the packages on the conveyor belt being shipped within days days.

"""

def shipWithinDays(weights, days):
    left, right = max(weights), sum(weights)
    
    # Function to check if given capacity allows shipping within days
    def canShip(cap):
        curr, need = 0, 1
        for w in weights:
            if curr + w > cap: # exceed capacity: start a new day
                need += 1
                curr = 0 
            curr += w
        return need <= days
    
    # Binary search for the smallest valid capacity
    while left < right:
        mid = (left + right) // 2
        if canShip(mid):
            right = mid # try smaller capacity
        else:
            left = mid + 1 # need more capacity
        
    return left

weights = [1,2,3,4,5,6,7,8,9,10]
days = 5
print(shipWithinDays(weights, days))