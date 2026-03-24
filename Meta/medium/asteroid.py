"""We are given an array asteroids of integers representing asteroids in a row. The indices of the asteroid in the array represent their relative position in space.

For each asteroid, the absolute value represents its size, and the sign represents its direction (positive meaning right, negative meaning left). Each asteroid moves at the same speed.

Find out the state of the asteroids after all collisions. If two asteroids meet, the smaller one will explode. If both are the same size, both will explode. Two asteroids moving in the same direction will never meet.

 """
 
def asteroidCollision(asteroids):
    stack = []
     
    for a in asteroids:
        #  Only collide if moving left and top is moving right
        while stack and a < 0 < stack[-1]:
            if stack[-1] < -a: # top is smaller
                stack.pop()
                continue
            elif stack[-1] == -a: # equal size, both explodes
                stack.pop()
            break # current asteroid dies or no more collision
        else:
            # No collision
            stack.append(a)
    
    return stack


print(asteroidCollision([5,10,-5]))  # [5,10]