"""
Google | Onsite | Go (Game)
Problem Statement:
You play a game of Go. You are given a board with some stones placed on it (w for white stone, b for black stone, e for empty spot). You are also given a new black stone to be placed on an empty spot. You must return the number of enemy stones that this move will capture .

Input Format:
The input is a 2D character matrix board representing the Go board, along with the row and column coordinates (row, col) for the new black stone .

Example 1:

text
Input: board = [
    [e, e, e, e, b, b, b],
    [e, e, e, e, b, w, b],
    [e, e, e, e, b, e, b],
    [e, e, e, e, e, e, e]
], row = 2, col = 5

Output: 1
Explanation: If you place a black stone on (2, 5) then you capture 1 white stone from the enemy.

Core Rule:
In Go, stones are captured when they are completely surrounded (all adjacent empty points, called "liberties," are filled) . The problem asks you to determine how many white stones would be captured immediately after placing the new black stone.
"""
DIRECTIONS = [(0, 1), (1, 0), (0, -1), (-1, 0)]

def capture_count(board, row, col):
    """
    Returns the number of white stones captured by placing a black stone
    at (row, col). Mutates the board temporarily and restores it.
    """
    # Edge case: empty board
    if not board or not board[0]:
        return 0    
    # Edge case: no white stones on the board
    has_white = any(cell == 'w' for row in board for cell in row)
    if not has_white:
        return 0
    
    m, n = len(board), len(board[0])
    visited = set()
    captured = 0
    
    # Temporarily place the stone
    board[row][col] = "b"
    
    def dfs(r, c):
        """
        Explores the white group containing (r, c). Returns (group_size, has_liberty).
        """
        visited.add((r, c))
        
        size = 1
        has_liberty = False
        
        for dr, dc in DIRECTIONS:
            nr, nc = r + dr, c + dc            
            if not (0 <= nr < m and 0 <= nc < n):
                continue
            
            if board[nr][nc] == "e":
                has_liberty = True
            elif board[nr][nc] == "w" and (nr, nc) not in visited:
                group_size, group_has_liberty = dfs(nr, nc)
                
                size += group_size
                has_liberty |= group_has_liberty
        
        return size, has_liberty
    
    # Pretend the new black stone has been placed
    for dr, dc in DIRECTIONS:
        nr, nc = row + dr, col + dc
        if not (0 <= nr < m and 0 <= nc < n):
            continue
        
        if board[nr][nc] == "w" and (nr, nc) not in visited:
            group_size, has_liberty = dfs(nr, nc)
            
            if not has_liberty:
                captured += group_size
    
    board[row][col] = "e"
    return captured
            

board = [
    ['e', 'e', 'e', 'e', 'b', 'b', 'b'],
    ['e', 'e', 'e', 'e', 'b', 'w', 'b'],
    ['e', 'e', 'e', 'e', 'b', 'e', 'b'],
    ['e', 'e', 'e', 'e', 'e', 'e', 'e']
]
print(capture_count(board, 2, 5))