"""You are installing a billboard and want it to have the largest height. The billboard will have two steel supports, one on each side. Each steel support must be an equal height.

You are given a collection of rods that can be welded together. For example, if you have rods of lengths 1, 2, and 3, you can weld them together to make a support of length 6.

Return the largest possible height of your billboard installation. If you cannot support the billboard, return 0."""

"""
diff = taller - shorter

For example,

Left = 10
Right = 7

diff = 3

dp[3] = 7

Knowing the shorter height and the difference completely determines the taller height:

taller = shorter + diff
Initial State

Before using any rods,

Left = 0
Right = 0

diff = 0
shorter = 0

So

dp = {0: 0}
Processing Each Rod

For every rod, we have three choices:

Ignore it.
Add it to the taller support.
Add it to the shorter support.

We iterate over a copy of the current DP because we're updating states.
"""
def tallestBillboard(rods):
    dp = {0: 0} # diff -> max height of the shorter support
    
    for rod in rods:
        current = dp.copy()
        
        for diff, shorter in current.items():
            # Put rod on taller side
            dp[diff + rod] = max(
                dp.get(diff + rod, 0),
                shorter
            )
            
            # Put rod on shorter side
            new_diff = abs(diff - rod)
            new_shorter = shorter + min(diff, rod)            
            dp[new_diff] = max(
                dp.get(new_diff, 0),
                new_shorter
            )
    
    return dp.get(0, 0)

# Example usage:
print(tallestBillboard([1, 2, 3, 6]))  # Output: 6
print(tallestBillboard([1, 2, 3, 4, 5, 6]))  # Output: 10
