"""
Given a  robot cleaner in a room modeled as a grid.

Each cell in the grid can be empty or blocked.Robotics

The robot cleaner with 4 given APIs can move forward, turn left or turn right. Each turn it made is 90 degrees.

When it tries to move into a blocked cell, its bumper sensor detects the obstacle and it stays on the current cell.

Design an algorithm to clean the entire room using only the 4 given APIs shown below.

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
"""

class MockRobot:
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
            dx, dy = MockRobot.dirs[nd]
            nx, ny = x + dx, y + dy
            
            # If not visited and movement is possible
            if (nx, ny) not in visited and robot.move():
                dfs(nx, ny, nd)
                go_back()
            
            # Turn robot to new direction
            robot.turnRight()
    
    dfs(0, 0, 0)

room = [
    [0, 0, 1],
    [0, 1, 1],
    [0, 0, 0]
]
robot = MockRobot(room, start_pos=(0, 0))
cleanRoom(robot)
robot.print_cleaned()


def cleanRoomOptimized(robot: MockRobot):
    visited = set()
    dirs = [(-1, 0), (0, 1), (1, 0), (0, -1)]
    
    def go_back():
        robot.turnRight()
        robot.turnRight()
        robot.move()
        robot.turnRight()
        robot.turnRight()
    
    def dfs(x, y, d):
        visited.add((x, y))
        robot.clean()
        
        for i in [0, 1, 3, 2]:
            nd = (d + i) % 4
            
            turns = (nd - d) % 4
            for _ in range(turns):
                robot.turnRight
            
            nx, ny = x + dirs[nd][0], y + dirs[nd][1]
            
            if (nx, ny) not in visited and robot.move():
                dfs(nx, ny, nd)
                go_back()
            
            d = nd
    
    dfs(0, 0, 0)
    
    
# class MockRobot:
#     # Directions in order: up, right, down, left
#     dirs = [(-1, 0), (0, 1), (1, 0), (0, -1)]

#     def __init__(self, room, start_pos=(0, 0)):
#         self.room = room
#         self.n = len(room)
#         self.m = len(room[0])
#         self.r, self.c = start_pos

#         if room[self.r][self.c] == 1:
#             raise ValueError("Robot cannot start on a blocked cell!")

#         self.dir_index = 0  # Initially facing UP
#         self.cleaned = set()

#     # ---- API ----
#     def move(self):
#         """
#         Moves forward one step in the current direction.
#         Returns True if movement is possible,
#         otherwise returns False and the robot stays in place.
#         """
#         dr, dc = MockRobot.dirs[self.dir_index]
#         nr, nc = self.r + dr, self.c + dc

#         # Check boundaries and walls
#         if 0 <= nr < self.n and 0 <= nc < self.m and self.room[nr][nc] == 0:
#             self.r, self.c = nr, nc
#             return True
#         return False

#     def turnLeft(self):
#         """Turns robot left by 90 degrees."""
#         self.dir_index = (self.dir_index - 1) % 4

#     def turnRight(self):
#         """Turns robot right by 90 degrees."""
#         self.dir_index = (self.dir_index + 1) % 4

#     def clean(self):
#         """Marks current cell as cleaned."""
#         self.cleaned.add((self.r, self.c))

#     # ---- Debug helpers ----
#     def print_state(self):
#         print("Robot at:", (self.r, self.c), "Facing:", self.dir_index)

#     def print_cleaned(self):
#         print("Cleaned cells:", self.cleaned)

# def cleanRoom(robot: MockRobot):
#     visited = set()
    
#     def go_back():
#         robot.turnRight()
#         robot.turnRight()
        
#         robot.move()
        
#         robot.turnRight()
#         robot.turnRight()
        
#     def dfs(r, c, direction):
#         visited.add((r, c))
#         robot.clean()
        
#         for i in range(4):
#             new_direction = (direction + i) % 4
            
#             dr, dc = robot.dirs[new_direction]
#             nr, nc = r + dr, c + dc
            
#             if (nr, nc) not in visited and robot.move():
#                 dfs(nr, nc, new_direction)
                
#                 go_back()
            
#             robot.turnRight()
    
#     dfs(0, 0, 0) 
    

# room = [
#     [1,1,1,1,1,0,1,1],
#     [1,1,1,0,1,0,1,1],  # (1,3) is now open
#     [1,0,1,1,1,1,1,1],
#     [0,0,0,1,0,0,0,0],
#     [1,1,1,1,1,1,1,1]
# ]
# robot = MockRobot(room, start_pos=(3, 5))
# cleanRoom(robot)

# print("Cleaned cells:", robot.cleaned)
# print("Number cleaned:", len(robot.cleaned))

