"""Given an integer array nums sorted in non-decreasing order and an integer target, return true if target is a majority element, or false otherwise.

A majority element in an array nums is an element that appears more than nums.length / 2 times in the array."""

def isMajorityElement(nums, target):
    n = len(nums)
    
    left, right = 0, n - 1
    first = -1
    
    while left <= right:
        mid = (left + right) // 2
        
        if nums[mid] == target:
            first = mid
            right = mid - 1
        elif nums[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    if first == -1:
        return False
    
    check_index = first + n // 2
    return check_index < n and nums[check_index] == target
            