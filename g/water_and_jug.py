"""You are given two jugs with capacities x liters and y liters. You have an infinite water supply. Return whether the total amount of water in both jugs may reach target using the following operations:

Fill either jug completely with water.
Completely empty either jug.
Pour water from one jug into another until the receiving jug is full, or the transferring jug is empty."""

import math

def canMeasureWater(x: int, y: int, target: int) -> bool:
    # If target exceeds total capacity, impossible
    if target > x + y:
        return False
    
    if target == 0:
        return True
    
    print(math.gcd(x, y))
    # Check GCD condition
    return target % math.gcd(x, y) == 0

print(canMeasureWater(3, 5, 4))   # True
print(canMeasureWater(2, 6, 5))   # False
print(canMeasureWater(1, 2, 3))   # True
print(canMeasureWater(0, 5, 5))   # True
