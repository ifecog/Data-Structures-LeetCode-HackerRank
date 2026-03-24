def solveSudoku(board):
    rows = [set() for _ in range(9)]
    cols = [set() for _ in range(9)]
    boxes = [set() for _ in range(9)]
    
    unsolved = []
    
    def get_box_idx(i, j):
        return (i//3)*3 + (j // 3)
    
    for i in range(9):
        for j in range(9):
            num = board[i][j]
            if num == '.':
                unsolved.append((i, j))
            else:
                rows[i].add(num)
                cols[j].add(num)
                boxes[get_box_idx(i, j)].add(num)
    
    def is_valid(i, j, num):
        return num not in rows[i] and num not in cols[j] and num not in boxes[get_box_idx(i, j)]
    
    def solve(pos):
        if pos == len(unsolved):
            return True
        
        i, j = unsolved[pos]
        for num in map(str, range(1, 10)):
            if is_valid(i, j, num):
                board[i][j] = num
                rows[i].add(num)
                cols[j].add(num)
                boxes[get_box_idx(i, j)].add(num)
                
                if solve(pos + 1):
                    return True
                
                board[i][j] = '.'
                rows[i].remove(num)
                cols[j].remove(num)
                boxes[get_box_idx(i, j)].remove(num)
        
        return False
    
    solve(0)
    
board = [
    ["5","3",".",".","7",".",".",".","."],
    ["6",".",".","1","9","5",".",".","."],
    [".","9","8",".",".",".",".","6","."],
    ["8",".",".",".","6",".",".",".","3"],
    ["4",".",".","8",".","3",".",".","1"],
    ["7",".",".",".","2",".",".",".","6"],
    [".","6",".",".",".",".","2","8","."],
    [".",".",".","4","1","9",".",".","5"],
    [".",".",".",".","8",".",".","7","9"]
]


solveSudoku(board)
for row in board:
    print(row)
