def singleNumber(nums):
    result = 0  # Start with 0 because XOR with 0 returns the number itself

    for num in nums:
        # XOR the current number with result
        # - duplicate numbers cancel out (x ^ x = 0)
        # - the unique number remains
        result ^= num

    return result  # This will be the number that appears once
