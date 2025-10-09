"""You are given an integer array height of length n. There are n vertical lines drawn such that the two endpoints of the ith line are (i, 0) and (i, height[i]).

Find two lines that together with the x-axis form a container, such that the container contains the most water.

Return the maximum amount of water a container can store.

Notice that you may not slant the container."""

def maxArea(height):
    left, right = 0, len(height) - 1
    max_area = 0
    
    while left < right:
        # Calculate the width and height of the current container
        width = right - left
        min_height = min(height[left], height[right])
        
        # Calculate the area and update max area
        area = width * min_height
        max_area = max(max_area, area)
        
        # Move the pointer of the smaller height inward
        if height[left] < height[right]:
            left += 1
        else:
            right -= 1
    
    return max_area


# Example usage
height = [1,8,6,2,5,4,8,3,7]
print(maxArea(height))