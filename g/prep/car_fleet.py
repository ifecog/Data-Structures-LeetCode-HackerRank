"""There are n cars at given miles away from the starting mile 0, traveling to reach the mile target.

You are given two integer arrays position and speed, both of length n, where position[i] is the starting mile of the ith car and speed[i] is the speed of the ith car in miles per hour.

A car cannot pass another car, but it can catch up and then travel next to it at the speed of the slower car.

A car fleet is a single car or a group of cars driving next to each other. The speed of the car fleet is the minimum speed of any car in the fleet.

If a car catches up to a car fleet at the mile target, it will still be considered as part of the car fleet.

Return the number of car fleets that will arrive at the destination.
"""

def carFleet(target: int, position: list[int], speed: list[int]) -> int:
    # Pair position and speed and sort by position descending
    cars = sorted(zip(position, speed), reverse=True)
    print(cars)
    
    stack = [] # stores time
    
    for pos, spd in cars:
        # Time for this car to reach the target
        time = (target - pos) / spd
        
        # If this car cannot catch the fleet ahead, it forms a new fleet
        if not stack or time > stack[-1]:
            stack.append(time)
        # Else: it catches up and joins the fleet ahead
    
    print(stack)
    return len(stack) # number of fleet if the number of distinct time in the stack

target = 12
position = [10, 8, 0, 5, 3]
speed = [2, 4, 1, 1, 3]
print(carFleet(target, position, speed)) 

"""There are n cars traveling at different speeds in the same direction along a one-lane road. You are given an array cars of length n, where cars[i] = [positioni, speedi] represents:

positioni is the distance between the ith car and the beginning of the road in meters. It is guaranteed that positioni < positioni+1.
speedi is the initial speed of the ith car in meters per second.
For simplicity, cars can be considered as points moving along the number line. Two cars collide when they occupy the same position. Once a car collides with another car, they unite and form a single car fleet. The cars in the formed fleet will have the same position and the same speed, which is the initial speed of the slowest car in the fleet.

Return an array answer, where answer[i] is the time, in seconds, at which the ith car collides with the next car, or -1 if the car does not collide with the next car. Answers within 10-5 of the actual answers are accepted."""


def getCollisionTimes(cars):
    n = len(cars)
    stack = [] # stores indices of cars/fleets ahead
    ans = [-1] * n
    
    # Process from right to left
    for i in range(n-1, -1, -1):
        pos_i, speed_i = cars[i]
        
        # Remove invalid collision candidates
        while stack:
            j = stack[-1]
            pos_j, speed_j = cars[j]
            
            # If current car is slower or same speed, it cannot catch j
            if speed_i <= speed_j:
                stack.pop()
                continue
                      
            # Compute collusion time with car j
            time = (pos_j - pos_i) / (speed_i - speed_j)
            
            # If j never collides or collision happens before j's own collision
            if ans[j] == -1 or time <= ans[j]:
                ans[i] = time
                break
            else:
                # j collides too early and is not reachcable
                stack.pop()
         
        # Add this car as a candidate for cars behind
        stack.append(i)
    
    return ans

cars = [[1,2],[2,1],[4,3],[7,2]]
print(getCollisionTimes(cars))

