"""You are given two arrays of strings that represent two inclusive events that happened on the same day, event1 and event2, where:

event1 = [startTime1, endTime1] and
event2 = [startTime2, endTime2].
Event times are valid 24 hours format in the form of HH:MM.

A conflict happens when two events have some non-empty intersection (i.e., some moment is common to both events).

Return true if there is a conflict between two events. Otherwise, return false."""

def haveConflict(event1, event2):
    def to_minutes(t):
        h, m = map(int, t.split(':'))
        return h * 60 + m
    
    start1, end1 = map(to_minutes, event1)
    start2, end2 = map(to_minutes, event2)
    
    return start1 <= end2 and start2 <= end1

# Example usage
event1 = ["01:15", "02:00"]
event2 = ["02:00", "03:00"]
print(haveConflict(event1, event2))