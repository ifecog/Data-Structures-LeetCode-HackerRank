"""Koko loves to eat bananas.  There are N piles of bananas, the i-th pile has piles[i] bananas.  The guards have gone and will come back in H hours.

Koko can decide her bananas-per-hour eating speed of K.  Each hour, she chooses some pile of bananas, and eats K bananas from that pile.  If the pile has less than K bananas, she eats all of them instead, and won't eat any more bananas during this hour.

Koko likes to eat slowly, but still wants to finish eating all the bananas before the guards come back.

Return the minimum integer K such that she can eat all the bananas within H hours."""
import math


def minEatingSpeed(piles, h):
    left = 1
    right = max(piles)
    
    # Helper function: deetermines if koko can finish eeating at speed k
    def can_finish(k):
        hours = 0
        for p in piles:
            hours += math.ceil(p / k)
        return hours <= h
    
    while left < right:
        mid = (left + right) // 2
        
        if can_finish(mid):
            right = mid # try slower on the leftt side
        else:
            left = mid + 1 # try faster speeds    
        
    return left
        
piles = [3, 6, 7, 11]
h = 8
print(minEatingSpeed(piles, h))


# Check bus trip