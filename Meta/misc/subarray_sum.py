"""Given an array of integers nums and an integer k, return the total number of subarrays whose sum equals to k.

A subarray is a contiguous non-empty sequence of elements within an array."""

# key: prefix sum value
# value: how many times this prefix sum has appeared so far

# sum(i, j) = prefix[j+1] - prefix[i]
# sum(i, j) == k; prefix[i] = prefix[j+1] - k

def subarraySum(nums, k):
    prefix_sums = {0: 1}
    current_sum = 0
    count = 0
    
    for num in nums:
        current_sum += num
        
        complement = current_sum - k
        
        if complement in prefix_sums:
            count += prefix_sums[complement]
        
        prefix_sums[current_sum] = prefix_sums.get(current_sum, 0) + 1
    
    return count


nums = [1,1,1]
k = 2
print(subarraySum(nums, k))


def subarraySumBrute(nums, k):
    n = len(nums)
    count = 0
    
    for i in range(n):
        curr_sum = 0
        for j in range(i, n):
            curr_sum += nums[j]
            if curr_sum == k:
                count += 1
    
    return count


