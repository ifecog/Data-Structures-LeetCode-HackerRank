"""Given an array of integers nums and an integer k, return the length of the longest subarray whose sum equals k"""


def maxSubArrayLen(nums, k):
    prefix_sum = 0
    prefix_map = {0: -1}
    max_len = 0
    
    for i, num in enumerate(nums):
        prefix_sum += num
        
        complement = prefix_sum - k
        if complement in prefix_map:
            max_len = max(max_len, i - prefix_map[complement])
        
        if prefix_sum not in prefix_map:
            prefix_map[prefix_sum] = i
    
    return max_len