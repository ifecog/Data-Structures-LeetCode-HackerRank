"""We are given a list schedule of employees, which represents the working time for each employee.

Each employee has a list of non-overlapping Intervals, and these intervals are in sorted order.

Return the list of finite intervals representing common, positive-length free time for all employees, also in sorted order.

Example 1:

Input: schedule = [[[1,2],[5,6]],[[1,3]],[[4,10]]]
Output: [[3,4]]"""

def employeeFreeTime(schedule):
    # Flatten all intervals
    intervals = []
    for emp in schedule:
        intervals.extend(emp)
        
    # Sort by start time
    intervals.sort(key=lambda i: i[0])
    
    # Merge intervals
    merged = []
    for interval in intervals:
        if not merged or interval[0] > merged[-1][1]:
            merged.append(interval)
        else:
            merged[-1][1] = max(merged[-1][1], interval[1])
    
    # Find gaps
    free = []
    for i in range(1, len(merged)):
        prev_end = merged[i-1][1]
        curr_start = merged[i][0]
        if prev_end < curr_start:
            free.append([prev_end, curr_start])
    
    return free

test = [
  [[1,2],[5,6]],
  [[1,3]],
  [[4,10]]
]
print(employeeFreeTime(test))