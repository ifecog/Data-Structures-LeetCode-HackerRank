"""Given a list of non-negative numbers and a target integer k, write a function to check if the array has a continuous subarray of size at least 2 that sums up to a multiple of k, that is, sums up to n*k where n is also an integer."""

def checkSubarraySum(nums, k):
    remainder_index = {0: -1} # {remainder: earliest index}
    prefix = 0
    
    for i, num in enumerate(nums):
        prefix += num
        
        if k != 0:
            prefix %= k
            
        if prefix in remainder_index:
            # Ensure subarray length >= 2
            if i - remainder_index[prefix] >= 2:
                return True
        else:
            remainder_index[prefix] = i
    
    return False

print(checkSubarraySum([23,2,6,4,7], 13)) # False