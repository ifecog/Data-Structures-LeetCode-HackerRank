"""Given an m x n binary matrix filled with 0's and 1's, find the largest square containing only 1's and return its area."""

# dp[i][j] is the side length of the largest square of 1s whose bottom-right corner is at (i, j)

# Transition rule
# if matrix[i][j] == 1:
#     dp[i][j] = 1 + min(
#         dp[i-1][j],
#         dp[i][j-1],
#         dp[i-1][j-1]
#     )
# This is because a square can only grow if all three neighbors support it

def maximalSquare(matrix):
    if not matrix or not matrix[0]:
        return 0
    
    m, n = len(matrix), len(matrix[0])
    dp = [[0] * (n) for _ in range(m)]
    max_side = 0
    
    for i in range(m):
        for j in range(n):
            if matrix[i][j] == "1":
                if i == 0 and j == 0:
                    dp[i][j] = 1
                else:
                    dp[i][j] = 1 + min(
                        dp[i-1][j],
                        dp[i][j-1],
                        dp[i-1][j-1]
                    )
                max_side = max(max_side, dp[i][j])
    
    return max_side**2


matrix = [["1","0","1","0","0"],["1","0","1","1","1"],["1","1","1","1","1"],["1","0","0","1","0"]]
print(maximalSquare(matrix))

"""Given an m x n binary matrix filled with 0's and 1's, find the largest square containing only 1's and return its area."""
"""A farmer wants to farm their land with the maximum area where good land is present. The land is represented as a matrix with 1s and 0s. 1s mean good land and 0s means bad land. The farmer wants to  farm in a square of good land with the maximum area. Please, help the farmer to find the maximum area of the land they can farm in good land."""


"""find largest squared length containing all same characters"""

def max_squared_length(grid: list[list[str]]) -> int:
    if not grid or not grid[0]:
        return 0
    
    m, n = len(grid), len(grid[0])
    dp = [[1] * n for _ in range(m)]
    max_side = 1
    
    for i in range(1, m):
        for j in range(1, n):
            if (grid[i][j] == grid[i-1][j] == grid[i][j-1] == grid[i-1][j-1]):
                dp[i][j] = 1 + min(
                    dp[i-1][j], dp[i][j-1], dp[i-1][j-1]
                )
            else:
                dp[i][j] = 1
            max_side = max(max_side, dp[i][j])
    
    return max_side * max_side


grid = [
    ['A', 'A', 'B', 'B'],
    ['A', 'A', 'B', 'B'],
    ['A', 'C', 'B', 'B'],
    ['A', 'A', 'A', 'A']
]

print("Largest squared length:", max_squared_length(grid)) 

"""Now, instead of a square, find the largest rectangular area containing all identical characters."""
def maximal_rectangle_identical(matrix):
    if not matrix or not matrix[0]:
        return 0
    
    m, n = len(matrix), len(matrix[0])
    max_area = 0
    
    unique_chars = set()
    for i in range(m):
        for j in range(n):
            unique_chars.add(matrix[i][j])
    
    for ch in unique_chars:
        max_area = max(max_area, _largest_rectangle_for_char(matrix, ch))
    
    return max_area


def _largest_rectangle_for_char(matrix, char):
    n = len(matrix[0])
    heights = [0] * n
    max_area = 0
    
    for row in matrix:
        for j in range(n):
            heights[j] = heights[j] + 1 if row[j] == char else 0
        
        max_area = max(max_area, _largest_rectangle_in_histogram(heights))
    
    return max_area


def _largest_rectangle_in_histogram(heights):
    """Classic largest rectangle in histogram problem."""
    heights = heights + [0]  # Sentinel to flush stack
    stack = []  # Indices of bars
    max_area = 0
    
    for i, h in enumerate(heights):
        while stack and heights[stack[-1]] > h:
            height = heights[stack.pop()]
            width = i if not stack else i - stack[-1] - 1
            max_area = max(max_area, height * width)
        stack.append(i)
    
    return max_area

grid = [
    ['A', 'A', 'B', 'B'],
    ['A', 'A', 'B', 'B'],
    ['A', 'C', 'B', 'B'],
    ['A', 'A', 'A', 'A']
]
print(maximal_rectangle_identical(grid))


"""What if you are allowed to change up to K characters in the subgrid to make them match? Find the largest square"""

def max_square_with_k_mutations(matrix, K, target_char):
    # dp[i][j][k] is the the maximum siide length ending at (i, j) with at most k mutations
    if not matrix or not matrix[0]:
        return 0
    
    m, n = len(matrix), len(matrix[0])
    dp = [[[0] * (K + 1) for _ in range(n)] for _ in range(m)]
    max_side = 0
    
    for i in range(m):
        for j in range(n):
            cost = 0 if matrix[i][j] == target_char else 1
            
            for k in range(cost, K + 1):
                if i == 0 or j == 0:
                    dp[i][j][k] = 1
                else:
                    dp[i][j][k] = 1 + min(
                        dp[i-1][j][k-cost],
                        dp[i][j-1][k-cost],
                        dp[i-1][j-1][k-cost]
                    )
                max_side = max(dp[i][j][k], cost)
                
    
    return max_side * max_side

# Example Verification
grid2 = [
    ['A', 'A', 'A'],
    ['A', 'B', 'A'], # 'B' can be mutated to 'A' if K >= 1
    ['A', 'A', 'A']
]
# Target 'A' with 1 allowed error should successfully create a 3x3 square (Area = 9)
print("Max Square Area (K=1):", max_square_with_k_mutations(grid2, 1, 'A')) # Output: 9
