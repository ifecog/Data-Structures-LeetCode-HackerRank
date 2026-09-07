"""You are given an integer n. There are n rooms numbered from 0 to n - 1.

You are given a 2D integer array meetings where meetings[i] = [starti, endi] means that a meeting will be held during the half-closed time interval [starti, endi). All the values of starti are unique.

Meetings are allocated to rooms in the following manner:

    Each meeting will take place in the unused room with the lowest number.
    If there are no available rooms, the meeting will be delayed until a room becomes free. The delayed meeting should have the same duration as the original meeting.
    When a room becomes unused, meetings that have an earlier original start time should be given the room.

Return the number of the room that held the most meetings. If there are multiple rooms, return the room with the lowest number.

A half-closed interval [a, b) is the interval between a and b including a and not including b."""

from heapq import heapify, heappop, heappush


def mostBooked(n, meetings):
    meetings.sort()
    busy_rooms = []  # (end_time, room_num)
    available_rooms = list(range(n))
    heapify(available_rooms)
    room_usage = [0] * n
    
    for start, end in meetings:
        # Free completed rooms
        while busy_rooms and busy_rooms[0][0] <= start:
            _, room = heappop(busy_rooms)
            heappush(available_rooms, room)
        
        # Get room (available or delayed)
        if not available_rooms:
            soonest_end, room = heappop(busy_rooms)
            duration = end - start
            start = soonest_end
            end = soonest_end + duration
        
        room = heappop(available_rooms) if available_rooms else room
        
        heappush(busy_rooms, (end, room))
        room_usage[room] += 1
    
    max_meetings = max(room_usage)
    return room_usage.index(max_meetings)


# Example usage:
n = 3
meetings = [[0, 10], [1, 5], [2, 7], [3, 4]]
print("Busiest Room:", mostBooked(n, meetings))

