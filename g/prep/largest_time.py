"""Given an array arr of 4 digits, find the latest 24-hour time that can be made using each digit exactly once.

24-hour times are formatted as "HH:MM", where HH is between 00 and 23, and MM is between 00 and 59. The earliest 24-hour time is 00:00, and the latest is 23:59.

Return the latest 24-hour time in "HH:MM" format. If no valid time can be made, return an empty string."""

from itertools import permutations

def largestTimeFromDigits(arr):
    max_time = -1
    res = ''
    
    for p in permutations(arr):
        hour = p[0] * 10 + p[1]
        minute = p[2] * 10 + p[3]
        
        if hour < 24 and minute < 60:
            total_minutes = hour * 60 + minute
            if total_minutes > max_time:
                max_time = total_minutes
                res = f"{p[0]}{p[1]}:{p[2]}{p[3]}"
    
    return res

arr = [1,2,3,4]
print(largestTimeFromDigits(arr))