"""Given an integer array nums and an integer k, return the number of good subarrays of nums.

A good array is an array where the number of different integers in that array is exactly k.

For example, [1,2,3,1,2] has 3 different integers: 1, 2, and 3.
A subarray is a contiguous part of an array.
"""

def subarraysWithKDistinct(nums: list[int], k: int) -> int:
    # Helper function to count subarrays with at most k diistinct integers
    def atMost(k):
        count = 0
        left = 0
        freq = {}
        
        for right in range(len(nums)):
            freq[nums[right]] = freq.get(nums[right], 0) + 1
            
            # Shrink window if we have more than k distinct integers
            while len(freq) > k:
                freq[nums[left]] -= 1
                if freq[nums[left]] == 0:
                    del freq[nums[left]]
                left += 1
            
            # Count all subarrays ending at right with k distinct characters
            count += (right - left + 1)
        
        return count
    
    # Number of subarrays with exactly k distinct integers =
    # Number of subarrays with at most k distinct integers - 
    # Number of subarrays with at most (k-1) distinct integers
    return atMost(k) - atMost(k-1)

nums = [1,2,1,2,3]
k = 2
print(subarraysWithKDistinct(nums, k))