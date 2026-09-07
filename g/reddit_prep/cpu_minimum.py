"""You are given a list of task start times and an integer taskLength.

Each task has the same length taskLength.

A task may start at its given start time or at any later time.

A CPU can run at most one task at a time.

Once a task starts on a CPU, it runs continuously for exactly taskLength time units.

Find the minimum number of CPUs needed so that all tasks finish as early as possible.

Return this minimum number of CPUs.

This is not the same as the meeting rooms problem, because tasks are allowed to start later than their given start time.
"""

from math import ceil

def minCpusNeeded(startTimes: list[int], taskLength: int) -> int:
    


startTimes = [1, 2, 3]
taskLength = 10
print(minCpusNeeded(startTimes, taskLength))