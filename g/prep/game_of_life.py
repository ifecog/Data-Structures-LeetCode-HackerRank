"""According to Wikipedia's article: "The Game of Life, also known simply as Life, is a cellular automaton devised by the British mathematician John Horton Conway in 1970."

The board is made up of an m x n grid of cells, where each cell has an initial state: live (represented by a 1) or dead (represented by a 0). Each cell interacts with its eight neighbors (horizontal, vertical, diagonal) using the following four rules (taken from the above Wikipedia article):

Any live cell with fewer than two live neighbors dies as if caused by under-population.
Any live cell with two or three live neighbors lives on to the next generation.
Any live cell with more than three live neighbors dies, as if by over-population.
Any dead cell with exactly three live neighbors becomes a live cell, as if by reproduction.
The next state of the board is determined by applying the above rules simultaneously to every cell in the current state of the m x n grid board. In this process, births and deaths occur simultaneously.

Given the current state of the board, update the board to reflect its next state.

Note that you do not need to return anything."""

from typing import List

def gameOfLife(board: List[List[int]]) -> None:
    m, n = len(board), len(board[0])
    
    directions = [
        (-1, -1), (-1, 0), (-1, 1),
        (0, -1),        (0, 1),
        (1, -1), (1, 0), (1, 1)
    ]
    
    def live_neighbors(i, j):
        count = 0
        for di, dj in directions:
            ni, nj = i + di, j + dj
            if 0 <= ni < m and 0 <= nj < n and board[ni][nj] in (1, 2):
                count += 1
        return count
    
    # First pass: mark transition
    for i in range(m):
        for j in range(n):
            ln = live_neighbors(i, j)
            
            if board[i][j] == 1:
                if ln < 2 or ln > 3:
                    board[i][j] = 2 # -> live to dead
            
            else:
                if ln == 3:
                    board[i][j] = 3 # -> dead to live
                    
    # Second pass: finalize states
    for i in range(m):
        for j in range(n):
            board[i][j] %= 2
    
board = [[0,1,0],[0,0,1],[1,1,1],[0,0,0]]
gameOfLife(board)
print(board)