"""You are installing a billboard and want it to have the largest height. The billboard will have two steel supports, one on each side. Each steel support must be an equal height.

You are given a collection of rods that can be welded together. For example, if you have rods of lengths 1, 2, and 3, you can weld them together to make a support of length 6.

Return the largest possible height of your billboard installation. If you cannot support the billboard, return 0."""

# State: Use a dictionary dp where the key is the current difference in height between the two supports (left_height - right_height), and the value is the maximum possible height of the taller support for that specific difference.
# Initial State: dp = {0: 0}. This represents a difference of 0 with a maximum height of 0.

def tallestBillboard(rods):
    # dp[difference] = max_height_of_taller_support
    dp = {0: 0}
    
    for h in rods:
        # Create a copy to avoid modifying the dictionary while iterating
        current_states = list(dp.items())
        for diff, taller in current_states:
            # Option 1: Add rod to the taller support
            new_diff_plus = diff + h
            dp[new_diff_plus] = max(dp.get(new_diff_plus, 0), taller + h)
            
            # Option 2: Add rod to the shorter support
            # The shorter support's height is (taller - diff)
            new_diff_minus = abs(diff - h)
            new_taller = max(taller, taller - diff + h)
            dp[new_diff_minus] = max(dp.get(new_diff_minus, 0), new_taller)
            
    # The answer is the maximum height when the difference is 0
    return dp.get(0, 0)

# Example usage:
print(tallestBillboard([1, 2, 3, 6]))  # Output: 6
print(tallestBillboard([1, 2, 3, 4, 5, 6]))  # Output: 10
