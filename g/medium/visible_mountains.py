"""You are given a 0-indexed 2D integer array peaks where peaks[i] = [xi, yi] states that mountain i has a peak at coordinates (xi, yi). A mountain can be described as a right-angled isosceles triangle, with its base along the x-axis and a right angle at its peak. More formally, the gradients of ascending and descending the mountain are 1 and -1 respectively.

A mountain is considered visible if its peak does not lie within another mountain (including the border of other mountains).

Return the number of visible mountains."""
from collections import Counter


def visibleMountains(peaks: list[list[int]]) -> int:
    # Convert each mountain into an interval on the x-axis
    intervals = []
    for x, y in peaks:
        left = x - y
        right = x + y
        intervals.append((left, right))
        
    # Count duplicate intervals
    freq = Counter(intervals)

    # Sort by left asc, right desc
    intervals.sort(key=lambda x: (x[0], -x[1]))

    visible = 0
    max_right = float('-inf')

    for left, right in intervals:
        # Check if this mountain is covered by any previous mountain
        is_covered = right <= max_right

        # Update max_right regardless (important!)
        max_right = max(max_right, right)

        # Count as visible only if:
        # 1. Not covered
        # 2. Not a duplicate
        if not is_covered and freq[(left, right)] == 1:
            visible += 1

    return visible
        
peaks = [[2,2],[2,2],[3,1]]
print(visibleMountains(peaks))