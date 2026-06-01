"""
Given an array of non-negative integers arr, you are initially positioned at start index of the array. When you are at index i, you can jump to i + arr[i] or i - arr[i], check if you can reach any index with value 0.

Notice that you can not jump outside of the array at any time."""

def canReach(arr, start):
    n = len(arr)
    visited = [False] * n
    
    def dfs(i):
        if not (0 <= i < n) or visited[i]:
            return False
        
        if arr[i] == 0:
            return True
        
        visited[i] = True
        
        return dfs(i + arr[i]) or dfs(i - arr[i])
    
    return dfs(start)

# from collections import deque

# def canReach(arr, start):
#     n = len(arr)
#     visited = [False] * n
#     queue = deque([start])
    
#     while queue:
#         i = queue.popleft()
        
#         if arr[i] == 0:
#             return True
        
#         if visited[i]:
#             continue
#         visited[i] = True
        
#         for next_i in [i + arr[i], i - arr[i]]:
#             if 0 <= next_i < n:
#                 queue.append(next_i)
                
#     return False


# Example usage
arr = [4,2,3,0,3,1,2]
start = 5
print(canReach(arr, start))