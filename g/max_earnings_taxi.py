"""There are n points on a road you are driving your taxi on. The n points on the road are labeled from 1 to n in the direction you are going, and you want to drive from point 1 to point n to make money by picking up passengers. You cannot change the direction of the taxi.

The passengers are represented by a 0-indexed 2D integer array rides, where rides[i] = [starti, endi, tipi] denotes the ith passenger requesting a ride from point starti to point endi who is willing to give a tipi dollar tip.

For each passenger i you pick up, you earn endi - starti + tipi dollars. You may only drive at most one passenger at a time.

Given n and rides, return the maximum number of dollars you can earn by picking up the passengers optimally.

Note: You may drop off a passenger and pick up a different passenger at the same point."""

import bisect

def maxTaxiEarnings(n: int, rides: list[list[int]]) -> int:
    if not rides:
        return 0
    
    # Sort rides by end point (where passenger is dropped off)
    rides.sort(key=lambda x: x[1])
    
    # dp_end[i] = end point of i-th decision state
    # dp_earning[i] = max earnings achievable ending at or before dp_end[i]
    # Both arrays are strictly increasing
    dp_end = [0]
    dp_earning = [0]
    
    for start, end, tip in rides:
        ride_earning = end - start + tip
        
        idx = bisect.bisect_right(dp_end, start) - 1
        
        # Include ride
        include_earning = dp_earning[idx] + ride_earning
        
        # Exclude earning
        exclude_earning = dp_earning[-1]
        
        if include_earning > exclude_earning:
            dp_end.append(end)
            dp_earning.append(include_earning)
    
    return dp_earning[-1]


n = 5
rides = [[2,5,4], [1,5,1]]
print(maxTaxiEarnings(n, rides))