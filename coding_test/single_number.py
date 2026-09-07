"""Given a non-empty array of integers nums, every element appears twice except for one. Find that single one. You must implement a solution with a linear runtime complexity and use only constant extra space."""

def singleNumber(nums):
    result = 0
    for num in nums:
        result ^= num
    return result

nums = [2, 2, 5, 4, 4]
print(singleNumber(nums))


"""Given an integer array nums where every element appears three times except for one, which appears exactly once. Find the single element and return it.

You must implement a solution with a linear runtime complexity and use only constant extra space."""
def singleNumberII(nums):
    # ones track bits that have appeared exactly once (MOD 3)
    # twos track bits that have appeared exactly twice (MOD 3)
    # appearing thricedefaults back to 0
    ones = twos = 0
    
    for num in nums:
        # Update ones (ones ^ num) -> if a bit is not in ones, xor adds it. If it is in ones, xor removes it
        # & ~twos removes bits that are currently in twos. If a bit is in twos, it should not be in ones
        # I'll do the same for twos
        ones = (ones ^ num) & ~twos
        twos =(twos ^ num) & ~ones
    
    return ones

print(singleNumberII([2, 2, 2, 1, 3, 1, 1]))