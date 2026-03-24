"""
You are controlling a robot that is located somewhere in a room. The room is modeled as an m x n binary grid where 0 represents a wall and 1 represents an empty slot.

The robot starts at an unknown location in the room that is guaranteed to be empty, and you do not have access to the grid, but you can move the robot using the given API Robot.

You are tasked to use the robot to clean the entire room (i.e., clean every empty cell in the room). The robot with the four given APIs can move forward, turn left, or turn right. Each turn is 90 degrees.

When the robot tries to move into a wall cell, its bumper sensor detects the obstacle, and it stays on the current cell.

Design an algorithm to clean the entire room using the following APIs:

interface Robot {
  // returns true if next cell is open and robot moves into the cell.
  // returns false if next cell is obstacle and robot stays on the current cell.
  boolean move();

  // Robot will stay on the same cell after calling turnLeft/turnRight.
  // Each turn will be 90 degrees.
  void turnLeft();
  void turnRight();

  // Clean the current cell.
  void clean();
}
Note that the initial direction of the robot will be facing up. You can assume all four edges of the grid are all surrounded by a wall.
"""

class MockRobot:
    """
    A full simulation of the LeetCode Robot API.
    
    Robot starts at `start_pos = (r, c)` and facing UP initially.
    
    Grid format (room):
        0 = empty cell
        1 = blocked cell
    """

    # Directions in order: up, right, down, left
    dirs = [(-1, 0), (0, 1), (1, 0), (0, -1)]

    def __init__(self, room, start_pos=(0, 0)):
        self.room = room
        self.n = len(room)
        self.m = len(room[0])
        self.r, self.c = start_pos

        if room[self.r][self.c] == 1:
            raise ValueError("Robot cannot start on a blocked cell!")

        self.dir_index = 0  # Initially facing UP
        self.cleaned = set()

    # ---- API ----
    def move(self):
        """
        Moves forward one step in the current direction.
        Returns True if movement is possible,
        otherwise returns False and the robot stays in place.
        """
        dr, dc = MockRobot.dirs[self.dir_index]
        nr, nc = self.r + dr, self.c + dc

        # Check boundaries and walls
        if 0 <= nr < self.n and 0 <= nc < self.m and self.room[nr][nc] == 0:
            self.r, self.c = nr, nc
            return True
        return False

    def turnLeft(self):
        """Turns robot left by 90 degrees."""
        self.dir_index = (self.dir_index - 1) % 4

    def turnRight(self):
        """Turns robot right by 90 degrees."""
        self.dir_index = (self.dir_index + 1) % 4

    def clean(self):
        """Marks current cell as cleaned."""
        self.cleaned.add((self.r, self.c))

    # ---- Debug helpers ----
    def print_state(self):
        print("Robot at:", (self.r, self.c), "Facing:", self.dir_index)

    def print_cleaned(self):
        print("Cleaned cells:", self.cleaned)

def cleanRoom(robot: MockRobot):
    visited = set()
    directions = [(0, -1), (-1, 0), (0, 1), (1, 0)]
    
    def go_back():
        robot.turnRight()
        robot.turnRight()
        robot.move()
        
        # Restore orientation
        robot.turnRight()
        robot.turnRight()
    
    def dfs(x, y, d):
        visited.add((x, y))
        robot.clean()
        
        for i in range(4):
            nd = (d + i) % 4
            nx = x + directions[nd][0]
            ny = y + directions[nd][1]
            
            # If not visited and movement is possible
            if (nx, ny) not in visited and robot.move():
                dfs(nx, ny, nd)
                go_back()
            
            # Turn robot to new direction
            robot.turnRight()
    
    dfs(0, 0, 0)
    
    
room = [
    [0,0,0],
    [1,0,1],
    [0,0,0]
]

robot = MockRobot(room, start_pos=(1,1))
cleanRoom(robot)

print("Cleaned cells:", robot.cleaned)
