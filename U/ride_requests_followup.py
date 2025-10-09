"""Follow up question they got: What if drivers get paid more for longer rides? How would you maximize earnings instead of ride count?"""

import bisect


def maxEarnings(requests):
    requests.sort(key=lambda i: i[1])
    n = len(requests)
    
    starts = [s for s, e in requests]
    ends = [e for s, e in requests]
    profits = [e - s for s, e in requests]
    
    # dp[i] is the maximum profit using first i rides
    dp = [0] * (n + 1)
    
    for i in range(1, n + 1):
        # Option 1: skip this ride
        option1 = dp[i - 1]
        
        # Option 2: Take this ride. Find first nonn-overlapping ride with binary search
        j = bisect.bisect_right(ends, starts[i - 1]) - 1
        
        option2 = dp[j] + profits[i - 1]
        
        dp[i] = max(option1, option2)
    
    return dp[n]


# Example
requests = [[1,3], [2,5], [4,7], [8,10]]
print(maxEarnings(requests)) 