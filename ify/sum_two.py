"""Given a 1-indexed array of integers numbers that is already sorted in non-decreasing order, find two numbers such that they add up to a specific target number. Let these two numbers be numbers[index1] and numbers[index2] where 1 <= index1 < index2 <= numbers.length.

Return the indices of the two numbers, index1 and index2, added by one as an integer array [index1, index2] of length 2.

The tests are generated such that there is exactly one solution. You may not use the same element twice.

Your solution must use only constant extra space."""
def twoSum(nums, target):
    n = len(nums)
    left, right = 0, n - 1
    
    while left < right:
        current_sum = nums[left] + nums[right]
        
        if current_sum == target:
            return [left + 1, right + 1]
        
        elif current_sum < target:
            left += 1
            
        else:
            right -= 1
            
    return [-1, -1]

# numbers = [2, 7, 11, 15]
# target = 9
# print(twoSum(numbers, target))  # Output: [1, 2]


# def two_sum(nums, target):
#     nums_indices = {}
   
#     for i, num in enumerate(nums):
#         complement = target - num
        
#         if complement in nums_indices:
#             return [nums_indices[complement], i]
        
#         nums_indices[num] = i
        
#     return [] 

# # Example usage:
# nums = [2, 7, 6, 5]
# target = 9
# result = two_sum(nums, target)
# print(result)
