"""Given an integer numRows, return the first numRows of Pascal's triangle.

In Pascal's triangle, each number is the sum of the two numbers directly above it as shown:"""

def generate(numRows):
    triangle = []
    
    for i in range(numRows):
        row = [1] * (i + 1)
        
        for j in range(1, i):
            row[j] = triangle[i - 1][j - 1] + triangle[i - 1][j]
            
        triangle.append(row)
    
    return triangle

print(generate(5))

# def generateParenthesis(n):
#     result = []
    
#     def backtrack(current, open_count, close_count):
#         # Base case: If the current string is complete
#         if len(current) == 2 * n:
#             result.append(current)
#             return
        
#         if open_count < n:
#             backtrack(current + '(', open_count + 1, close_count)
        
#         if close_count < open_count:
#             backtrack(current + ')', open_count, close_count + 1)
        
#     backtrack('', 0, 0)
    
#     return result

# print(generateParenthesis(2))