"""Given an integer array nums and an integer k, return the number of non-empty subarrays that have a sum divisible by k.

A subarray is a contiguous part of an array."""

def subarrayDivByK(nums, k):
    prefix_sum = {0: 1}
    current_sum = 0
    count = 0
    
    for num in nums:
        current_sum += num
        
        remainder = current_sum % k
        
        if remainder in prefix_sum:
            count += prefix_sum[remainder]
        
        prefix_sum[remainder] = prefix_sum.get(remainder, 0) + 1
    
    return count


nums = [4,5,0,-2,-3,1]
k = 5
print(subarrayDivByK(nums, k))