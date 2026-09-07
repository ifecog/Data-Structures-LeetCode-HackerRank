"""Let's play the minesweeper game (Wikipedia, online game)!

You are given an m x n char matrix board representing the game board where:

    'M' represents an unrevealed mine,
    'E' represents an unrevealed empty square,
    'B' represents a revealed blank square that has no adjacent mines (i.e., above, below, left, right, and all 4 diagonals),
    digit ('1' to '8') represents how many mines are adjacent to this revealed square, and
    'X' represents a revealed mine.

You are also given an integer array click where click = [clickr, clickc] represents the next click position among all the unrevealed squares ('M' or 'E').

Return the board after revealing this position according to the following rules:

    If a mine 'M' is revealed, then the game is over. You should change it to 'X'.
    If an empty square 'E' with no adjacent mines is revealed, then change it to a revealed blank 'B' and all of its adjacent unrevealed squares should be revealed recursively.
    If an empty square 'E' with at least one adjacent mine is revealed, then change it to a digit ('1' to '8') representing the number of adjacent mines.
    Return the board when no more squares will be revealed.
"""
def updateBoard(board, click):
    m, n = len(board), len(board[0])
    directions = [
        (-1, -1), (-1, 0), (-1, 1),
        (0, -1), (0, 1),
        (1, -1), (1, 0), (1, 1)
    ]
    
    r, c = click
    
    # Helper function to count adjacent mines
    def count_mines(i, j):
        count = 0
        for di, dj in directions:
            ni, nj = i + di, j + dj            
            if 0 <= ni < m and 0 <= nj < n and board[ni][nj] == 'M':
                count += 1        
        return count
    
    def dfs(i, j):
        if not (0 <= i < m and 0 <= j < n) or board[i][j] != 'E':
            return
        
        # Count adjacent mines
        mine_count = count_mines(i, j)
        
        if mine_count > 0:
            board[i][j] = str(mine_count)
        else:
            board[i][j] = 'B'
            for di, dj in directions:
                dfs(i+di, j+dj)
    
    # Handle the click
    if board[r][c] == 'M':
        board[r][c] = 'X' # game over
    else:
        dfs(r, c)
    
    return board

board = [
    ["E", "E", "E", "E", "E"],
    ["E", "E", "M", "E", "E"],
    ["E", "E", "E", "E", "E"],
    ["E", "E", "E", "E", "E"]
]
click = [3, 0]

updated = updateBoard(board, click)
for row in updated:
    print(row)

# check Game of Life