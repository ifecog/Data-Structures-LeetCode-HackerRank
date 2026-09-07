"""Google Cloud Platform wants to optimize server task distribution. You are given a list of tasks, where each task is represented as [start_time, end_time, financial_weight].Some tasks overlap in time. Write a function to find the maximum total financial weight you can obtain by executing a subset of non-overlapping tasks."""

from bisect import bisect_right


def financialWeight(tasks: list[list[int]]) -> int:
    if not tasks:
        return 0
    
    tasks.sort(key=lambda i: i[1])
    
    # dp_end[i] is the end time of the ith recorded task
    # dp_weight[i] if the total financial weight up to end[i]
    dp_end = [0]
    dp_weight = [0]
    
    # We either use this .i.e. add to the current weight or we skip
    
    for start, end, weight in tasks:
        idx = bisect_right(dp_end, start) - 1
        
        include_weight = dp_weight[idx] + weight
        exclude_weight = dp_weight[-1]
        
        if include_weight > exclude_weight:
            if end == dp_end[-1]:
                dp_weight[-1] = include_weight
            else:          
                dp_end.append(end)
                dp_weight.append(include_weight)
    
    return dp_weight[-1]

# Comprehensive Test Suite
tasks = [[1, 3, 50], [2, 4, 10], [3, 5, 40], [3, 5, 60]]  # Duplicate end times (5)
print(financialWeight(tasks))  # Expected Output: 110 (Task 1 + Task 4)