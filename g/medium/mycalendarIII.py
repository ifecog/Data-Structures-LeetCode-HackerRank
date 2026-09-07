"""Implement a MyCalendarThree class to store your events. A new event can always be added.

Your class will have one method, book(int start, int end). Formally, this represents a booking on the half open interval [start, end), the range of real numbers x such that start <= x < end.

A K-booking happens when K events have some non-empty intersection (ie., there is some time that is common to all K events.)

For each call to the method MyCalendar.book, return an integer K representing the largest integer such that there exists a K-booking in the calendar.

Your class will be called like this: MyCalendarThree cal = new MyCalendarThree(); MyCalendarThree.book(start, end)
"""

class MyCalendarThree:
    def __init__(self):
        self.timeline = {} # time -> delta (1 for start, -1 for end)
        
    def book(self, startTime: int, endTime: int) -> int:
        # Mark the start and end of the new event
        self.timeline[startTime] = self.timeline.get(startTime, 0) + 1
        self.timeline[endTime] = self.timeline.get(endTime, 0) - 1
        
        # Sort keys and sweep to find max concurrent bookings
        current = 0
        max_overlap = 0
        
        for time in sorted(self.timeline.keys()):
            current += self.timeline[time]
            max_overlap = max(max_overlap, current)
            
        print(sorted(self.timeline.items()))

        return max_overlap


calendar = MyCalendarThree()
print(calendar.book(10, 20)) # returns 1
print(calendar.book(50, 60)) # returns 1
print(calendar.book(10, 40)) # returns 2
print(calendar.book(5, 15)) # returns 3
print(calendar.book(5, 10)) # returns 3
print(calendar.book(25, 55)) # returns 3