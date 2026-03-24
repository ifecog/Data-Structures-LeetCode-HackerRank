"""You are given an integer array nums of length n and an integer numSlots such that 2 * numSlots >= n. There are numSlots slots numbered from 1 to numSlots.

You have to place all n integers into the slots such that each slot contains at most two numbers. The AND sum of a given placement is the sum of the bitwise AND of every number with its respective slot number.

For example, the AND sum of placing the numbers [1, 3] into slot 1 and [4, 6] into slot 2 is equal to (1 AND 1) + (3 AND 1) + (4 AND 2) + (6 AND 2) = 1 + 1 + 0 + 2 = 4.
Return the maximum possible AND sum of nums given numSlots slots."""

def maximumANDSum(nums, numSlots):
    n = len(nums)
    memo = {}

    # dp(i, slots) returns the maximum AND sum achievable by placing
    # numbers nums[i:] given the current usage of slots.
    # - i: index of the number we are currently placing
    # - slots: tuple of length numSlots, each element 0/1/2 = how many numbers are in that slot
    def dp(i, slots):
        # Base case: all numbers placed
        if i == n:
            return 0
        if (i, slots) in memo:
            return memo[(i, slots)]

        maxANDsum = 0
        # Try placing nums[i] into any slot that has < 2 numbers
        for j in range(numSlots):
            if slots[j] < 2:
                # Create a new slot state with one more number in this slot
                new_slots = list(slots)
                new_slots[j] += 1

                # AND gain for placing nums[i] in slot j+1
                gain = nums[i] & (j + 1)

                # Recurse for the next number
                maxANDsum = max(
                    maxANDsum,
                    gain + dp(i + 1, tuple(new_slots))  # convert list to tuple for memoization
                )
                
        memo[(i, slots)] = maxANDsum
        return maxANDsum

    # Start DP with index 0 and all slots empty
    return dp(0, tuple([0] * numSlots))


nums = [1,2,3,4,5,6]
numSlots = 3
print(maximumANDSum(nums, numSlots))