"""Given an array of integers heights representing the histogram's bar height where the width of each bar is 1, return the area of the largest rectangle in the histogram"""

def largestRectangleArea(heights):
    stack = []  # stores indices
    max_area = 0
    heights.append(0)  # Sentinel to flush out remaining bars

    for i, h in enumerate(heights):
        # Maintain increasing stack
        while stack and heights[stack[-1]] > h:
            height = heights[stack.pop()]  # height of the popped bar
            # Width is from the bar before the popped one to current index
            width = i if not stack else i - stack[-1] - 1
            max_area = max(max_area, height * width)

        stack.append(i)

    return max_area



# Example usage
heights = [2,1,5,6,2,3]
print(largestRectangleArea(heights))