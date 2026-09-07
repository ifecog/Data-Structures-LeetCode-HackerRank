"""We have n jobs, where every job is scheduled to be done from startTime[i] to endTime[i], obtaining a profit of profit[i].

You're given the startTime, endTime and profit arrays, return the maximum profit you can take such that there are no two jobs in the subset with overlapping time range.

If you choose a job that ends at time X you will be able to start another job that starts at time X."""

import bisect


def jobScheduling(startTime, endTime, profit):
    # Combine all jobs into tuples and sort them by endtimes
    jobs = sorted(zip(startTime, endTime, profit), key=lambda i: i[1])
    print(jobs)
    
    # Initialize dp arrays
    # dp_end[i] = end time of the ith recorded job
    # dp_profit[i] = max profit achievable up to dp_end[i]
    dp_end = [0] # Base case: time = 0
    dp_profit = [0] # Base case: profit = 0
    
    # Process jobs one by one
    for s, e, p in jobs:
        # Find the last job that ends before or at s using binary search
        idx = bisect.bisect_right(dp_end, s) - 1
        
        # If we include this job -> profit = profit at idx + current profit
        include_profit = dp_profit[idx] + p
        
        # If we exclude this job -> profit = dp_profit[-1]
        exclude_profit = dp_profit[-1]
        
        if include_profit > exclude_profit:
            dp_end.append(e)
            dp_profit.append(include_profit)
        
    return dp_profit[-1]


# Example usage
start  = [1,2,3,3]
end    = [3,4,5,6]
profit = [50,10,40,70]

print(jobScheduling(start, end, profit))
  
    