from collections import Counter, defaultdict, deque, OrderedDict
from functools import lru_cache
import bisect, random, math, heapq, ipaddress
from sortedcontainers import SortedList
from typing import Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def addTwoNumbers(l1, l2):
    s1, s2 = [], []
    
    while l1:
        s1.append(l1.val)
        l1 = l1.next
    while l2:
        s2.append(l2.val)
        l2 = l2.next
    
    carry = 0
    head = None
    
    while s1 or s2 or carry:
        val1 = s1.pop() if s1 else 0
        val2 = s2.pop() if s2 else 0
        
        total = val1 + val2 + carry
        digit = total % 10
        carry = total // 10
        
        node = ListNode(digit)
        node.next = head
        head = node
    
    return head



def removeInvalidParentheses(s):
    def is_valid(str):
        balance = 0
        for ch in st:
            if ch == '(':
                balance += 1
            elif ch == ')':
                balance -= 1
            if balance < 0:
                return False
        return balance == 0
    
    res = []
    queue = deque([s])
    visited = {s}
    found_valid = False
    
    while queue:
        curr = queue.popleft()
        
        if is_valid(curr):
            res.append(curr)
            found_valid = True
        
        for i in range(len(curr)):
            if curr[i] not in '()':
                continue
            
            new_str = curr[:i] + curr[i+1:]
            if new_str not in visited:
                visited.add(new_str)
                queue.append(new_str)
    
    return res
        


def shortestDistance(grid):
    if not grid or not grid[0]:
        return -1

    m, n = len(grid), len(grid[0])
    directions = [(0, -1), (-1, 0), (0, 1), (1, 0)]
    
    buildings = [(i, j) for i in range(m) for j in range(n) if grid[i][j] == 1]
    num_buildings = len(buildings)
    
    distance = [[0] * n for _ in range(m)]
    reach = [[0] * n for _ in range(m)]

    for bi, bj in buildings:
        queue = deque([(bi, bj, 0)])
        visited = [[False] * n for _ in range(m)]
        visited[bi][bj] = True
        
        while queue:
            i, j, dist = queue.popleft()
            
            if dist > 0 and grid[i][j] == 0:
                distance[i][j] += dist
                reach[i][j] += 1
                
            for di, dj in directions:
                ni, nj = i + di, j + dj
                if 0 <= ni < m and 0 <= nj < n and not visitied[ni][nj]:
                    if grid[ni][nj] == 0:
                        visited[ni][nj] = True
                        queue.append((ni, nj, dist + 1))
                        
    min_distance = float('inf')
    for i in range(m):
        for j in range(n):
            if grid[i][j] = 0 and reach[i][j] == num_buildings:
                min_distance = min(min_distance, dist[i][j])
        
    return -1 if min_distance == float('inf') else min_distance
            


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
    


def findSecretWord(words, master):
    def match_count(w1, w2):
        return sum(c1 == c2 for c1, c2 in zip(w1, w2))
    
    candidates = words[:]
    
    for _ in range(30):
        if not candidates:
            return
        
        min_max_group = float('inf')
        guess_word = candidates[0]
        
        for w in candidates:
            groups = defaultdict(int)
            for x in candidates:
                count = match_count(w, x)
                groups[count] += 1
            
            worst_case = max(groups.values())
            if worst_case < min_max_group:
                min_max_group = worst_case
                guess_word = w
        
        matches = master.guess(guess_word)
        if matches == 6:
            continue
        
        candidates = [w for w in candidates if match_count(w, guess_word) == matches]
    
    return None


def largestIsland(grid):
    if not grid:
        return 0
    
    n = len(grid)
    directions = [(0, -1), (-1, 0), (0, 1), (1, 0)]
    label = 2
    island_areas = defaultdict(int)
    
    def dfs(i, j, curr_label):
        if not (0 <= i < m and 0 <= j < n) or grid[i][j] != 1:
            return 0
        grid[i][j] == curr_label
        
        area = 1
        for di, dj in directions:
            area += (i+di, j+dj, curr_label)
        return area
    
    for i in range(n):
        for j in range(n):
            if grid[i][j] == 1:
                area = dfs(i, j, label)
                island_areas[label] = area
                label += 1
    
    max_area = max(island_areas.values(), default=0)
    
    for i in range(n):
        for j in range(n):
            if grid[i][j] == 0:
                curr_area = 1
                adjacent_islands = set()
                
                for di, dj in directions:
                    ni, nj = i + di, j + dj
                    if 0 <= ni < n and 0 <= nj < n:
                        island_idx = grid[ni][nj]
                        
                        if island_idx > 1 and island_idx not in adjacent_islands:
                            adjacent_islands.add(island_idx)
                            curr_area += island_areas[island_idx]
                
                max_area = max(max_area, curr_area)
    
    return max_area if max_area > 0 else n * n
                            


def candy(ratings):
    n = len(ratings)
    candies = [1] * n
    
    for i in range(1, n):
        if ratings[i] > ratings[i-1]:
            candies[i] = candies[i-1] + 1
    
    for i in range(n-2, -1, -1):
        if ratings[i] > ratings[i+1]:
            candies[i] = max(candies[i], candies[i+1] + 1)
            
    return sum(candies)


def findMedianSortedArrays(nums1, nums2):
    if len(nums1) > len(nums2):
        nums1, nums2 = nums2, nums1
    
    m, n = len(nums1), len(nums2)
    total = m + n
    half = total // 2
    
    left, right = 0, m
    while left <= right:
        i = (left + right) // 2
        j = half - i
        
        left1 = nums1[i-1] if i > 0 else float('-inf')
        right1 = nums1[i] if i < m else float('inf')
        left2 = nums2[j-1] if j > 0 else float('-inf')
        right2 = nums2[j] if j < n else float('inf')
        
        if left1 <= right2 and left2 <= right1:
            if total % 2 == 1:
                return min(right1, right2)
            return (max(left1, left2) + min(right1, right2)) / 2
        
        elif left2 > right2:
            right = i - 1
        else:
            left = i + 1