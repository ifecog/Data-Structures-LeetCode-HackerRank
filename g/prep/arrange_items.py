
"""
    Arrange items in an m x n grid such that each item appears exactly
    its given quantity of times and all occurrences of the same item
    are connected via horizontal or vertical adjacency.

    Args:
        m: Number of rows in the grid
        n: Number of columns in the grid
        items: A list of (item_id, quantity) pairs

    Returns:
        An m x n matrix representing a valid arrangement.
        If no valid arrangement exists, return an empty list.
"""

def arrange_items(m: int, n: int, items: list[tuple[str, int]]) -> list[list[str]]:
    if sum(q for _, q in items) != m * n:
        return []
    
    items.sort(key=lambda i: -i[1])    
    print(items)
    grid = [[None] * n for _ in range(m)]
    
    # dfs function to attempt to place remaining cells of an item after (r, c) to ensure connectivity
    def dfs_fill(r, c, item, remaining, placed) -> bool:
        if remaining == 0:
            return True
        if not (0 <= r < m and 0 <= c < n) or grid[r][c] is not None:
            return False
        
        # Place items
        grid[r][c] = item
        placed.append((r, c))
        
        # Expand in all directions
        for dr, dc in [(0, -1), (-1, 0), (0, 1), (1, 0)]:
            if dfs_fill(r+dr, c+dc, item, remaining-1, placed):
                return True

        # Undo placement
        grid[r][c] = None
        placed.pop()
        return False
    
    # Backtracking algo to place all items
    def backtrack(item_idx) -> bool:
        if item_idx == len(items):
            return True

        item, qty = items[item_idx]
        
        # Try every empty cell as a starting point
        for i in range(m):
            for j in range(n):
                if grid[i][j] is None:
                    placed = []
                    
                    # Try to grow a connected component
                    if dfs_fill(i, j, item, qty, placed):
                        if backtrack(item_idx + 1):
                            return True
                    
                    # Backtrack: remove placed cells
                    for pi, pj in placed:
                        grid[pi][pj] = None
        
        return False
    
    if backtrack(0):
        return grid
    
    return []


m = 3
n = 4
items = [
    ("A", 4),
    ("B", 3),
    ("C", 5)
]
print(arrange_items(m, n, items))


def maxFreeTime(eventTime, k, startTime, endTime):
    n = len(startTime)
    
    gaps = [0] * (n + 1)
    gaps[0] = startTime[0] - 0
    for i in range(1, n):
        gaps[i] = startTime[i] - endTime[i-1]
    gaps[n] = eventTime - endTime[n-1]
    
    if k >= n:
        total_busy = sum(endTime[i] - startTime[i] for i in range(n))
        return eventTime - total_busy
    
    window_size = k + 1
    curr_sum = sum(gaps[:window_size])
    max_free = curr_sum
    
    for i in range(window_size, len(gaps)):
        curr_sum = gaps[i] - gaps[i-window_size]
        max_free = max(max_free, curr_sum)
    
    return max_free

eventTime = 30
k = 2
startTime = [1,15,17]
endTime = [14,17,29]
# meetings = [[1, 2], [3, 5]]
print(maxFreeTime(eventTime, k, startTime, endTime))