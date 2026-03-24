"""Given an integer array nums, return the length of the longest strictly increasing subsequence."""

import bisect

def lengthOfLIS(nums):
    sub = []
    
    for num in nums:
        # Find the position where num should be placed
        pos = bisect.bisect_left(sub, num)
        
        # If number is bigger than all elements in the sub, append it
        if pos == len(sub):
            bisect.insort(sub, num)
        else:
            # Replace the first element that is >= num
            sub[pos] = num
            
    return len(sub)

# Example usage
nums = [10, 9, 2, 5, 3, 7, 101, 18]
print(lengthOfLIS(nums)) 
