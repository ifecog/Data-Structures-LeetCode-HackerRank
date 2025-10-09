"""Given an integer array nums, return true if any value appears at least twice in the array, and return false if every element is distinct."""

def containsDuplicate(nums):
    seen = set()
    for num in nums:
        if num in seen:
            return True
        seen.add(num)
        
    return False


def containsNearbyDuplicate(nums, k):
    seen = set()
    
    for i, num in enumerate(nums):
        if num in seen:
            return True
        seen.add(num)
        
        if len(seen) > k:
            seen.remove(nums[i - k])
    
    return False