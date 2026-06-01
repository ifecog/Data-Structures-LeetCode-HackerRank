"""The n-queens puzzle is the problem of placing n queens on an n x n chessboard such that no two queens attack each other.

Given an integer n, return all distinct solutions to the n-queens puzzle. You may return the answer in any order.

Each solution contains a distinct board configuration of the n-queens' placement, where 'Q' and '.' both indicate a queen and an empty space, respectively."""

def solveNQueens(n):
    board = [['.'] * n for _ in range(n)]
    res = []
    
    cols = set() # attacked columns
    diag1 = set()    # attacked \ diagonals (r - c)
    diag2 = set()    # attacked / diagonals (r + c)

    def backtrack(r):
        # If all queens are placed, store solution
        if r == n:
            res.append([''.join(row) for row in board])
            return
        
        for c in range(n):
            # Skip if column or diagonals under attack
            if c in cols or (r - c) in diag1 or (r + c) in diag2:
                continue
            
            # Place queen
            board[r][c] = 'Q'
            cols.add(c)
            diag1.add(r - c)
            diag2.add(r + c)
            
            backtrack(r + 1)
            
            # Backtrack (remove queen)
            board[r][c] = '.'
            cols.remove(c)
            diag1.remove(r - c)
            diag2.remove(r + c)
                
    backtrack(0)
    return res


print(solveNQueens(4))

# O(n!) time and O(n2) space