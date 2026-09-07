"""Your car starts at position 0 and speed +1 on an infinite number line. Your car can go into negative positions. Your car drives automatically according to a sequence of instructions 'A' (accelerate) and 'R' (reverse):

When you get an instruction 'A', your car does the following:
position += speed
speed *= 2
When you get an instruction 'R', your car does the following:
If your speed is positive then speed = -1
otherwise speed = 1
Your position stays the same.
For example, after commands "AAR", your car goes to positions 0 --> 1 --> 3 --> 3, and your speed goes to 1 --> 2 --> 4 --> -1.

Given a target position target, return the length of the shortest sequence of instructions to get there."""

from collections import deque


def racecar(target):
    queue = deque([(0, 1, 0)]) # pos, speed, moves
    visited = {(0, 1)} # pos, speed
    
    while queue:
        pos, speed, moves = queue.popleft()
        
        if pos == target:
            return moves
        
        # Move A (Acceleration)
        new_pos = pos + speed
        new_speed = speed * 2
        if (new_pos, new_speed) not in visited and 0 <= new_pos <= 2 * target:
            visited.add((new_pos, new_speed))
            queue.append((new_pos, new_speed, moves + 1))
            
        # Move R (Reverse)
        new_speed = -1 if speed > 0 else 1
        if (pos, new_speed) not in visited:
            visited.add((pos, new_speed))
            queue.append((pos, new_speed, moves + 1))
            
    return -1


# Example usage
target = 3
print(racecar(target))