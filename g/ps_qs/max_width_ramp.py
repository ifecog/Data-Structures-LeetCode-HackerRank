"""A ramp in an integer array nums is a pair (i, j) for which i < j and nums[i] <= nums[j]. The width of such a ramp is j - i.

Given an integer array nums, return the maximum width of a ramp in nums. If there is no ramp in nums, return 0."""

def maxWidthRamp(nums: list[int]) -> int:
    n = len(nums)
    stack = []
    max_width = 0
    
    # Build decreasing stack of indices
    for i in range(n):
        if not stack or nums[i] < nums[stack[-1]]:
            stack.append(i)
    
    # Scan from the right
    for j in range(n - 1, -1, -1):
        while stack and nums[stack[-1]] <= nums[j]:
            i = stack.pop()
            max_width = max(max_width, j - i)
    
    return max_width
    

nums = [6,0,8,2,1,5]
print(maxWidthRamp(nums))

"""Find maximum length of a substring of a string with first charachter lexicographically smaller than its last charachter.

assume string length 10^5 char long, assume 26 small case english letters in string

solve it in linear time.

input : "dbabcb"
output : 4"""

def maxLengthSUbstring(s: str) -> int:
    n = len(s)
    stack = []
    
    for i in range(n):
        if not stack or s[i] < s[stack[-1]]:
            stack.append(i)
    
    max_len = 0
    for j in range(n - 1, -1, -1):
        while stack and s[stack[-1]] <= s[j]:
            i = stack.pop()
            max_len = max(max_len, j - i)
    return max_len

s = "dbabcb"
print(maxLengthSUbstring(s))