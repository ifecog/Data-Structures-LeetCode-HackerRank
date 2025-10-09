"""You are given a 0-indexed integer array nums of size n, and a 0-indexed integer array pattern of size m consisting of integers -1, 0, and 1.

A nums[i..j] of size m + 1 is said to match the pattern if the following conditions hold for each element pattern[k]:

```
nums[i + k + 1] > nums[i + k] if pattern[k] == 1.
nums[i + k + 1] == nums[i + k] if pattern[k] == 0.
nums[i + k + 1] < nums[i + k] if pattern[k] == -1.
```

Return the count of subarrays in nums that match the pattern.
"""

def countMatchingSubarrays(nums, pattern):
    n = len(nums)
    m = len(pattern)
    count = 0

    for i in range(n - m):
        match = True
        
        for k in range(m):
            diff = nums[i + k + 1] - nums[i + k]
            
            # Translate difference into pattern match: 1, 0, -1
            if pattern[k] == 1 and diff <= 0:
                match = False
                break
            elif pattern[k] == 0 and diff != 0:
                match = False
                break
            elif pattern[k] == -1 and diff >= 0:
                match = False
                break
            
        if match:
            count += 1
     
    return count

# Example usage
nums = [1, 2, 3, 2, 1]
pattern = [1, -1]
print(countMatchingSubarrays(nums, pattern))