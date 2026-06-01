"""You are given a 0-indexed array of positive integers nums. Find the number of triplets (i, j, k) that meet the following conditions:

0 <= i < j < k < nums.length
nums[i], nums[j], and nums[k] are pairwise distinct.
In other words, nums[i] != nums[j], nums[i] != nums[k], and nums[j] != nums[k].
Return the number of triplets that meet the conditions."""

from collections import Counter

def unequalTriplets(nums):
    # Count how many times each value appears
    freq = Counter(nums)

    left_count = 0     # Total count of elements to the left
    remaining = len(nums)
    result = 0

    # Iterate over each distinct value
    for count in freq.values():
        # Remove current value's count from the right side
        remaining -= count

        # Count triplets where:
        # - first value comes from the left
        # - second value is current
        # - third value comes from the right
        result += left_count * count * remaining

        # Move current value into the left side
        left_count += count

    return result


nums = [4, 4, 2, 4, 3]
print(unequalTriplets(nums))