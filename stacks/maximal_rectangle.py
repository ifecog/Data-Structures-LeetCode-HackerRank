"""Given a rows x cols binary matrix filled with 0's and 1's, find the largest rectangle containing only 1's and return its area."""


def maxRectangle(matrix):
    if not matrix or not matrix[0]:
        return 0
    
    m, n = len(matrix), len(matrix[0])
    heights = [0] * n
    max_area = 0
    
    def largestRectangleArea(heights):
        stack = []
        max_area = 0
        # Append 0 to handle remaining bars in stack
        heights.append(0)
        
        for i in range(len(heights)):
            while stack and heights[stack[-1]] > heights[i]:
                height = heights[stack.pop()]
                width = i if not stack else i - stack[-1] - 1
                max_area = max(max_area, height * width)
            stack.append(i)
        
        # Remove the appended 0 to keep original heights unchanged
        # heights.pop()
        return max_area
    
    for row in matrix:
        for j in range(n):
            # Update heights: increment if '1', reset if '0'
            if row[j] == '1' or row[j] == 1:
                heights[j] += 1
            else:
                heights[j] = 0
        
        # Calculate max rectangle ending at current row
        max_area = max(max_area, largestRectangleArea(heights[:]))
    
    return max_area

# Example usage
matrix = [["1","0","1","0","0"],["1","0","1","1","1"],["1","1","1","1","1"],["1","0","0","1","0"]]
print(maxRectangle(matrix))
            
            