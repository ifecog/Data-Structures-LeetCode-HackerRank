"""Given an array nums sorted in non-decreasing order, and a number target, return True if and only if target is a majority element.

A majority element is an element that appears more than N/2 times in an array of length N."""

"""Key Insight

If target appears more than N/2 times, then:

Its first occurrence will be at or before index N//2

And the element at index N//2 must be target

So we just need to:

Binary-search for the first occurrence of target

Check whether nums[first_index + N//2] == target"""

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
        return False # target not found
    
    # Check majority condition
    check_index = first + n // 2
    return check_index < n and nums[check_index] == target


nums = [1,2,2,2,2,3,4]
target = 2

print(isMajorityElement(nums, target))
