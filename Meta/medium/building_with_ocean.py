"""There are n buildings in a line. You are given an integer array heights of size n that represents the heights of the buildings in the line.

The ocean is to the right of the buildings. A building has an ocean view if the building can see the ocean without obstructions. Formally, a building has an ocean view if all the buildings to its right have a smaller height.

Return a list of indices (0-indexed) of buildings that have an ocean view, sorted in increasing order."""

def findBuildings(heights):
    n = len(heights)
    max_height = 0
    res = []
    
    for i in range(n - 1, -1, -1):
        if heights[i] > max_height:
            res.append(i)
            max_height = heights[i]
    
    return res[::-1]            


heights = [4,2,3,2,1]
print(findBuildings(heights))