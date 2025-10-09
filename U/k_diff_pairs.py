"""Given an array of integers nums and an integer k, return the number of unique k-diff pairs in the array.

A k-diff pair is an integer pair (nums[i], nums[j]), where the following are true:

0 <= i, j < nums.length
i != j
|nums[i] - nums[j]| == k
Notice that |val| denotes the absolute value of val."""

from collections import Counter

def findPairs(nums, k):
    if k < 0:
        return 0
    
    counter = Counter(nums)
    count = 0
    
    if k == 0:
        return sum(1 for val in counter.values() if val > 1)
    else:
        for num in counter:
            if num + k in counter:
                count += 1
                
    return count


nums = [3,1,4,1,5]
k = 2
print(findPairs(nums, k))