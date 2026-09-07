"""Given an integer array nums sorted in non-decreasing order, return an array of the squares of each number sorted in non-decreasing order.
    """
#     nums_square = [i ** 2 for i in nums]
#     nums_square.sort()
#     return nums_square

def sortedSquares(nums):
    n = len(nums)
    left, right = 0, n - 1
    pos = n - 1
    res = [0] * n
    
    while left <= right:
        left_square, right_square = nums[left]**2, nums[right]**2
        if left_square > right_square:
            res[pos] = left_square
            left += 1
        else:
            res[pos] = right_square
            right -= 1
        pos -= 1
    
    return res
            

# Example usage:
nums = [-4, -1, 0, 3, 10]
result = sortedSquares(nums)
print(result)