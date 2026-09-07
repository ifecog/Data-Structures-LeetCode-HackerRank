"""You are implementing a program to use as your calendar. We can add a new event if adding the event will not cause a double booking.

A double booking happens when two events have some non-empty intersection (i.e., some moment is common to both events.).

The event can be represented as a pair of integers startTime and endTime that represents a booking on the half-open interval [startTime, endTime), the range of real numbers x such that startTime <= x < endTime.

Implement the MyCalendar class:

MyCalendar() Initializes the calendar object.
boolean book(int startTime, int endTime) Returns true if the event can be added to the calendar successfully without causing a double booking. Otherwise, return false and do not add the event to the calendar."""

class MyCalendar:
    def __init__(self):
        # Sorted list of (startTime, endTime) intervals
        # Invariant: always sorted by startTime
        self.intervals = []

    def book(self, startTime: int, endTime: int) -> bool:
        # Binary search for insertion position
        # Find the first interval whose start >= new event's start
        left, right = 0, len(self.intervals)

        while left < right:
            mid = (left + right) // 2
            if self.intervals[mid][0] < startTime:  # FIX: compare start times
                left = mid + 1
            else:
                right = mid

        # At this point, left is our insertion position
        # Check overlap with the NEXT interval (the one at position left)
        # Overlap condition: existing.start < newEvent.end
        # [existing.start ----) overlaps [newStart ---- newEnd) if existing.start < newEnd
        if left < len(self.intervals) and self.intervals[left][0] < endTime:
            return False

        # Check overlap with the PREVIOUS interval (the one at position left - 1)
        # Overlap condition: newEvent.start < existing.end
        # [existingStart ---- existing.end) overlaps if newStart < existing.end
        if left > 0 and startTime < self.intervals[left - 1][1]:
            return False

        # No overlap — safe to insert
        self.intervals.insert(left, (startTime, endTime))
        return True


# Test cases
myCalendar = MyCalendar()
print(myCalendar.book(10, 20))  # True  ✅
print(myCalendar.book(15, 25))  # False ❌ overlaps [10,20)
print(myCalendar.book(20, 30))  # True  ✅ [20,30) starts exactly where [10,20) ends — no overlap
print(myCalendar.book(5, 10))   # True  ✅ ends exactly where [10,20) starts — no overlap
print(myCalendar.book(8, 12))   # False ❌ overlaps [5,10) and [10,20)
