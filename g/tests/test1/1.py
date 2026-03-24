"""Problem: Interval Coverage Queries

You’re given:

A list of intervals intervals, where each interval is represented as [start, end] (inclusive).

A list of integers queries.

For each query value q, determine how many intervals contain q.

An interval [s, e] contains q if:

s ≤ q ≤ e

Function Signature
def countIntervals(intervals: List[List[int]], queries: List[int]) -> List[int]

Example
intervals = [[1, 4], [2, 6], [8, 10]]
queries = [2, 5, 7, 9]

Output: [2, 1, 0, 1]


Explanation

2 is covered by [1,4] and [2,6]

5 is covered by [2,6]

7 is covered by no interval

9 is covered by [8,10]

Constraints

1 ≤ len(intervals), len(queries) ≤ 2 × 10⁵

Interval bounds can be large (0 to 10⁹)

What Google is evaluating

Can you avoid brute force?

Can you reason about sorting, binary search, sweep line, or prefix sums?

Can you explain time & space tradeoffs?

Follow-ups the interviewer may ask

What if there are millions of queries but intervals rarely change?

How would your solution change if intervals were added dynamically?

Can you reduce memory usage?

👉 Solve this first.
Write clean code, explain your approach, and state complexity."""

import bisect

def rangeOverlayCount(intervals: list[list[int]], queries: list[int]) -> list[int]:
    starts = sorted(s for s, _ in intervals)
    ends = sorted(e for _, e in intervals)
    # print(starts)
    # print(ends)
    
    res = []
    
    for q in queries:
        started = bisect.bisect_right(starts, q)
        ended = bisect.bisect_left(ends, q)
        res.append(started - ended)
        # intervals started by q - intervals ended before q
    
    return res
    
    
intervals = [[1,4],[2,5],[7,10]]
queries = [2,6,8]
print(rangeOverlayCount(intervals, queries))
# answer = [2,0,1]