"""You are implementing a program to use as your calendar. We can add a new event if adding the event will not cause a triple booking.

A triple booking happens when three events have some non-empty intersection (i.e., some moment is common to all the three events.).

The event can be represented as a pair of integers startTime and endTime that represents a booking on the half-open interval [startTime, endTime), the range of real numbers x such that startTime <= x < endTime.

Implement the MyCalendarTwo class:

    MyCalendarTwo() Initializes the calendar object.
    boolean book(int startTime, int endTime) Returns true if the event can be added to the calendar successfully without causing a triple booking. Otherwise, return false and do not add the event to the calendar.
"""

class MyCalendarTwo:
    def __init__(self):
        self.booked = []
        self.overlaps = []
        
    def book(self, start, end):
        # Check if it overlaps with an already double-booked interval
        for s, e in self.overlaps:
            if max(s, start) < min(e, end):
                return False # Tripple booking would occur
            
        for s, e in self.booked:
            if max(s, start) < min(e, end): # There is an overlap
                self.overlaps.append((max(s, start), min(e, end)))
                
        # Add the new event to the booked
        self.booked.append((start, end))
        return True
        
        
calendar = MyCalendarTwo()
print(calendar.book(10, 20))  # Returns True
print(calendar.book(50, 60))  # Returns True
print(calendar.book(10, 40))  # Returns True (overlaps with first event but no triple booking)
print(calendar.book(5, 15))   # Returns False (would cause triple booking with first and third events)
print(calendar.book(5, 10))   # Returns True (no overlap with any existing event)
print(calendar.book(25, 55))  # Returns False (would cause triple booking with second and third events)