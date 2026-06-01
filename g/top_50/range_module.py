"""A Range Module is a module that tracks ranges of numbers. Design a data structure to track the ranges represented as half-open intervals and query about them.

A half-open interval [left, right) denotes all the real numbers x where left <= x < right.

Implement the RangeModule class:

RangeModule() Initializes the object of the data structure.
void addRange(int left, int right) Adds the half-open interval [left, right), tracking every real number in that interval. Adding an interval that partially overlaps with currently tracked numbers should add any numbers in the interval [left, right) that are not already tracked.
boolean queryRange(int left, int right) Returns true if every real number in the interval [left, right) is currently being tracked, and false otherwise.
void removeRange(int left, int right) Stops tracking every real number currently being tracked in the half-open interval [left, right)."""

class RangeModule:

    def __init__(self):
        # This will store non-overlapping intervals, sorted by start
        self.ranges = []

    def addRange(self, left: int, right: int) -> None:
        new_ranges = []
        i = 0

        # Iterate over existing intervals
        while i < len(self.ranges):
            start, end = self.ranges[i]

            if end < left:
                # Current interval ends before the new one starts → no overlap
                new_ranges.append([start, end])
            elif start > right:
                # Current interval starts after the new one ends → also no overlap
                break
            else:
                # Overlap exists → merge overlapping intervals
                left = min(left, start)
                right = max(right, end)

            i += 1

        # Insert the merged interval
        new_ranges.append([left, right])

        # Add the rest of the non-overlapping intervals after the merged one
        new_ranges.extend(self.ranges[i:])

        # Replace old intervals with the new list
        self.ranges = new_ranges

    def queryRange(self, left: int, right: int) -> bool:
        for start, end in self.ranges:
            if start <= left and right <= end:
                # Found an interval that fully contains the query range
                return True
            if end >= right:
                # No interval will help beyond this point
                break
        return False

    def removeRange(self, left: int, right: int) -> None:
        new_ranges = []

        for start, end in self.ranges:
            if end <= left or start >= right:
                # No overlap with [left, right) → keep the interval
                new_ranges.append([start, end])
            else:
                # Overlap exists → we may need to trim or split the interval

                if start < left:
                    # Keep the left-side piece before the removed range
                    new_ranges.append([start, left])

                if right < end:
                    # Keep the right-side piece after the removed range
                    new_ranges.append([right, end])

        # Update with the trimmed list
        self.ranges = new_ranges



# Example usage
rm = RangeModule()

rm.addRange(10, 20)
rm.queryRange(10, 20)  # True

rm.addRange(15, 25)
rm.queryRange(15, 20)  # True

rm.removeRange(14, 16)
rm.queryRange(10, 14)  # True
rm.queryRange(16, 17)  # True
rm.queryRange(14, 16)  # False

rm.addRange(5, 30)
rm.queryRange(1, 35)   # False