"""You are given an array points, an integer angle, and your location, where location = [posx, posy] and points[i] = [xi, yi] both denote integral coordinates on the X-Y plane.

Initially, you are facing directly east from your position. You cannot move from your position, but you can rotate. In other words, posx and posy cannot be changed. Your field of view in degrees is represented by angle, determining how wide you can see from any given view direction. Let d be the amount in degrees that you rotate counterclockwise. Then, your field of view is the inclusive range of angles [d - angle/2, d + angle/2].

You can see some set of points if, for each point, the angle formed by the point, your position, and the immediate east direction from your position is in your field of view.

There can be multiple points at one coordinate. There may be points at your location, and you can always see these points regardless of your rotation. Points do not obstruct your vision to other points.

Return the maximum number of points you can see."""
import math


def visiblePoints(points, angle, location):
    px, py = location
    
    # Same position: points exactly at our location
    same_position = 0
    angles = []
    
    # 1. Convert each point to an angle
    for x, y in points:
        if (x, y) == (px, py):
            same_position += 1
            continue
        
        theta = math.degrees(math.atan2(y - py, x - px))
        angles.append(theta)
        
        
    angles.sort()
    
    # 2. Duplicate angles to handle circular wrap-around
    extended = angles + [a + 360 for a in angles]
    print(extended)
    
    max_visible = 0
    left = 0
    
    # Sliding window
    for right in range(len(extended)):
        while extended[right] - extended[left] > angle:
            left += 1
        
        max_visible = max(max_visible, right - left + 1)
    
    return max_visible + same_position


points = [[2,1],[2,2],[3,3]]
angle = 90
location = [1,1]
print(visiblePoints(points, angle, location))