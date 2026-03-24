"""You are painting a fence of n posts with k different colors. You must paint the posts following these rules:

Every post must be painted exactly one color.
There cannot be three or more consecutive posts with the same color.
Given the two integers n and k, return the number of ways you can paint the fence."""

# diff[i] = ways to paint first i posts where post i differs from post i-1
# same[i] = ways to paint first i posts where post i is the same as post i-1
# diff[1] = k
# same[1] = 0

def numWays(n, k):
    # Edge cases
    if n == 0: 
        return 0
    if n == 1: 
        return k  # Can paint 1 post in k ways
    if n == 2: 
        return k * k  # Each post can be any of k colors independently
    
    # Base cases for the recurrence
    prev2 = k      # f(1) = k
    prev1 = k * k  # f(2) = k²
    
    # Build up from post 3 to post n
    for i in range(3, n + 1):
        # Apply the recurrence: f(i) = (k-1) * [f(i-1) + f(i-2)]
        curr = (k - 1) * (prev1 + prev2)
        
        # Slide the window forward
        prev2 = prev1
        prev1 = curr
    
    return prev1  # f(n)


print(numWays(3, 2))