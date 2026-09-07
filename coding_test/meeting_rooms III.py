"""You are given an integer n. There are n rooms numbered from 0 to n - 1.

You are given a 2D integer array meetings where meetings[i] = [starti, endi] means that a meeting will be held during the half-closed time interval [starti, endi). All the values of starti are unique.

Meetings are allocated to rooms in the following manner:

    Each meeting will take place in the unused room with the lowest number.
    If there are no available rooms, the meeting will be delayed until a room becomes free. The delayed meeting should have the same duration as the original meeting.
    When a room becomes unused, meetings that have an earlier original start time should be given the room.

Return the number of the room that held the most meetings. If there are multiple rooms, return the room with the lowest number.

A half-closed interval [a, b) is the interval between a and b including a and not including b."""

import heapq


def mostBooked(n, meetings):
    meetings.sort()
    
    occupied_rooms = [] # Min-heap (end_time, room_number)
    
    available_rooms = list(range(n)) # Initially, all rooms are free
    heapq.heapify(available_rooms)
    
    # Count how many meetings each room handles
    room_usage = [0] * n
    
    for start, end in meetings:
        # Free up rooms that have completed their meetings by start time.
        while occupied_rooms and occupied_rooms[0][0] <= start:
            freed_end_time, freed_room = heapq.heappop(occupied_rooms)
            heapq.heappush(available_rooms, freed_room)
        
        if available_rooms:
            room = heapq.heappop(available_rooms)
        else:
            # If no room is free, delay the meeting until the earliest room one is available
            soonest_end_time, room = heapq.heappop(occupied_rooms)
            start, end = soonest_end_time, soonest_end_time + (end - start)
            
        heapq.heappush(occupied_rooms, (end, room))
        room_usage[room] += 1
    
    max_meetings = max(room_usage)
    return room_usage.index(max_meetings)


# Example usage:
n = 3
meetings = [[0, 10], [1, 5], [2, 7], [3, 4]]
print("Busiest Room:", mostBooked(n, meetings))

