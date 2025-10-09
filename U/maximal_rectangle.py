"""Given a rows x cols binary matrix filled with 0's and 1's, find the largest rectangle containing only 1's and return its area."""


def maxRectangle(matrix):
    if not matrix:
        return 0
    
    m, n = len(matrix), len(matrix[0])
    heights = [0] * n
    max_area = 0
    
    def largestRectangleArea(heights):
        stack = [] # (index, height)
        max_area = 0
        heights.append(0)
        
        for i, h in enumerate(heights):
            while stack and heights[stack[-1]] > h:
                height = heights[stack.pop()]
                width = i if not stack else i - stack[-1] - 1
                max_area = max(max_area, height * width)
            
            stack.append(i)
        
        return max_area
    
    for row in matrix:
        for j in range(n):
            # If the cell is '1', increase the height count for that column. If it's '0', reset the column height to 0
            if row[j] == '1' or row[j] == 1:
                heights[j] += 1
            else:
                heights[j] = 0
                           
        max_area = max(max_area, largestRectangleArea(heights))
    
    return max_area


# Example usage
matrix = [["1","0","1","0","0"],["1","0","1","1","1"],["1","1","1","1","1"],["1","0","0","1","0"]]
print(maxRectangle(matrix))
            
            