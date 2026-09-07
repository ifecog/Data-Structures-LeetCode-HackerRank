"""
You are given a list of on-call rotation intervals. Each interval is a dictionary with keys name, start, and end, representing a half-open interval [start, end).

Produce a consolidated on-call schedule where each output segment is a maximal non-empty time range during which the exact set of people on call does not change. Output segments must be sorted by start, and any time range where nobody is on call must be omitted.

If the same person appears in multiple overlapping or duplicate intervals, they should appear only once in the output names for any time they are active. If two adjacent ranges have the same active set, they must be merged into one maximal segment.

Return each output segment as a dictionary with keys start, end, and names, where names is a lexicographically sorted list of unique names.

Examples
Example 1
Input
[{'name': 'A', 'start': 10, 'end': 50}, {'name': 'B', 'start': 20, 'end': 60}, {'name': 'C', 'start': 30, 'end': 40}, {'name': 'D', 'start': 30, 'end': 40}]
Output
[{'start': 10, 'end': 20, 'names': ['A']}, {'start': 20, 'end': 30, 'names': ['A', 'B']}, {'start': 30, 'end': 40, 'names': ['A', 'B', 'C', 'D']}, {'start': 40, 'end': 50, 'names': ['A', 'B']}, {'start': 50, 'end': 60, 'names': ['B']}]"""

from collections import defaultdict

def solution(intervals):
    if not intervals:
        return []

    # Collect critical times
    times = set()
    for interval in intervals:
        times.add(interval["start"])
        times.add(interval["end"])
        
    sorted_times = sorted(times)
    print(sorted_times)
    res = []
    
    for i in range(len(sorted_times) - 1):
        start = sorted_times[i]
        end = sorted_times[i + 1]
        
        # Find all active names in this segment
        active_names = set()
        for interval in intervals:
            if interval["start"] <= start <= interval["end"]:
                active_names.add(interval["name"])
        
        print(active_names)
        if active_names:
            # Merge with previous if same active set
            if res and res[-1]["end"] == start and res[-1]["names"] == sorted(active_names):
                res[-1]["end"] = end
            else:
                res.append({
                    "start": start,
                    "end": end,
                    "names": sorted(active_names)
                })
    
    return res
    

intervals = [{'name': 'A', 'start': 10, 'end': 50}, {'name': 'B', 'start': 20, 'end': 60}, {'name': 'C', 'start': 30, 'end': 40}, {'name': 'D', 'start': 30, 'end': 40}]
print(solution(intervals))