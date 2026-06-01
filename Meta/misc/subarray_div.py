"""Given an integer array nums and an integer k, return the number of non-empty subarrays that have a sum divisible by k.

A subarray is a contiguous part of an array."""

def subarraysDivByK(nums, k):
    remainder_count = {0: 1}
    curr_sum = 0
    count = 0
    
    for num in nums:
        curr_sum += num
        
        if k == 0:
            continue
        
        remainder = curr_sum % k
        if remainder in remainder_count:
            count += remainder_count[remainder]
        
        remainder_count[remainder] = remainder_count.get(remainder, 0) + 1
    
    return count


print(subarraysDivByK([4,5,0,-2,-3,1], 5))   # 7
print(subarraysDivByK([5], 5))               # 1
print(subarraysDivByK([1,2,3], 3))           # 3 → ([1,2], [3], [1,2,3])
