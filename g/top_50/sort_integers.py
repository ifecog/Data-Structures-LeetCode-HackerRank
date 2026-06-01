"""The power of an integer x is defined as the number of steps needed to transform x into 1 using the following steps:

if x is even then x = x / 2
if x is odd then x = 3 * x + 1
For example, the power of x = 3 is 7 because 3 needs 7 steps to become 1 (3 --> 10 --> 5 --> 16 --> 8 --> 4 --> 2 --> 1).

Given three integers lo, hi and k. The task is to sort all integers in the interval [lo, hi] by the power value in ascending order, if two or more integers have the same power value sort them by ascending order.

Return the kth integer in the range [lo, hi] sorted by the power value.

Notice that for any integer x (lo <= x <= hi) it is guaranteed that x will transform into 1 using these steps and that the power of x is will fit in a 32-bit signed integer."""

from functools import lru_cache

def getKth(lo, hi, k):
    
    @lru_cache(None)
    def power(x):
        if x == 1:
            return 0
        if x % 2 == 0:
            return 1 + power(x // 2)
        else:
            return 1 + power(3 * x + 1)
    
    # Generate list of (power(x), x)
    nums = [(power(x), x) for x in range(lo, hi + 1)]
    nums.sort()
    print(nums)
    
    return nums[k - 1][1]

# Example usage
print(getKth(12, 15, 2))