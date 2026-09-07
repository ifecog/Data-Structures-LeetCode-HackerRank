"""Given an array of integers nums containing n + 1 integers where each integer is in the range [1, n] inclusive.

There is only one repeated number in nums, return this repeated number.

You must solve the problem without modifying the array nums and using only constant extra space."""

def findDuplicate(nums: list[int]) -> int:
    # Find the intersection point
    slow = nums[0]
    fast = nums[0]
    
    while True:
        slow = nums[slow]
        fast = nums[nums[fast]]
        if slow == fast:
            break
        
    # Find the entry point of the cycle
    slow = nums[0]
    while slow != fast:
        slow = nums[slow]
        fast = nums[fast]
    
    return slow


nums = [1,3,4,2,2]
print(findDuplicate(nums))

"""Proof: At Least One Duplicate Must Exist
The Pigeonhole Principle:
Statement: If you have n+1 items placed into n boxes, at least one box must contain more than one item.

Apply to the problem:

Array has n+1 numbers

Each number is in range [1, n] → there are only n possible values

By pigeonhole principle, with n+1 numbers and only n values, at least one value must appear more than once

Example:

text
n = 4, array has 5 numbers
Values can only be: 1, 2, 3, 4 (only 4 possible values)
5 numbers placed into 4 values → at least one value repeats ✓
"""