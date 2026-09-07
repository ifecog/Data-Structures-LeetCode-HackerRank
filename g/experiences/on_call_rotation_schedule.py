"""Given on-call rotation schedule for multiple people by: their name, start time and end time of the rotation:

Abby 1 10
Ben 5 7
Carla 6 12
David 15 17

Your goal is to return rotation table without overlapping periods representing who is on call during that time. Return "Start time", "End time" and list of on-call people:

1 5 Abby
5 6 Abby, Ben
6 7 Abby, Ben, Carla
7 10 Abby, Carla
10 12 Carla"""

def on_call_schedule(rotations: list[tuple[str, int, int]]) -> list[tuple[int, int, list[str]]]:
    # Collect all unique timepoints
    time_points = set()
    for _, start, end in rotations:
        time_points.update([start, end])
    
    sorted_times = sorted(time_points)
    print(sorted_times)
    result = []
    
    for i in range(len(sorted_times) - 1):
        t1 = sorted_times[i]
        t2 = sorted_times[i+1]
        
        # Find everyone on call during [t1, t2]
        on_call = [
            name for name, start, end in rotations if start <= t1 < end
        ]
        
        if on_call:
            result.append((t1, t2, on_call))
    
    return result


def onCallScheduleSweepLine(rotations):
    events = []    
    for name, start, end in rotations:
        events.append((start, 1, name)) # start
        events.append((end, 0, name)) # end
    events.sort()
    # print(events)
    
    active = set()
    result = []
    
    i = 0   
    while i < len(events):
        current_time = events[i][0]
        
        # Process all events at current time
        while i < len(events) and events[i][0] == current_time:
            _, type, name = events[i]
            
            if type == 1:
                active.add(name)
            else:
                active.remove(name)
            
            i += 1
            
        if i == len(events):
            break
        
        next_time = events[i][0]
        
        if active and current_time != next_time:
            result.append((current_time, next_time, sorted(active)))
    
    return result
        


rotations = [
    ("Abby", 1, 10),
    ("Ben", 5, 7),
    ("Carla", 6, 12),
    ("David", 15, 17),
]
print(on_call_schedule(rotations))
print(onCallScheduleSweepLine(rotations))