"""You have a long flowerbed in which some of the plots are planted, and some are not. However, flowers cannot be planted in adjacent plots.

Given an integer array flowerbed containing 0's and 1's, where 0 means empty and 1 means not empty, and an integer n, return true if n new flowers can be planted in the flowerbed without violating the no-adjacent-flowers rule and false otherwise.
"""
 
def canPlaceFlowers(flowerbed: list[int], n: int) -> bool:
    L = len(flowerbed)
    count = 0
    
    for i in range(L):
        if n <= 0:
            return 0
        
        if flowerbed[i] == 0:
            # Check left and right neighbors
            prev_empty = (i == 0) or (flowerbed[i-1] == 0)
            next_empty = (i == L - 1) or (flowerbed[i+1] == 0)
            
            if prev_empty and next_empty:
                flowerbed[i] = 1
                count += 1
                if count >= n:
                    return True
    
    return count >= n