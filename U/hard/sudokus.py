def solve_sudoku(board):
    rows = [set() for _ in range(9)]
    cols = [set() for _ in range(9)]
    boxes = [set() for _ in range(9)]

    # Store coordinates of all empty cells
    empties = []
    
    # Initialize tracking cells and find all emmpty cells
    for i in range(9):
        for j in range(9):
            num = board[i][j]
            
            if num == '.':
                empties.append((i, j))
            else:
                rows[i].add(num)
                cols[j].add(num)
                box_idx = (i // 3) * 3 + (j // 3)
                boxes[box_idx].add(num)
        
    # Check if placing num at (i, j) is valid         
    def is_valid(i, j, num):
        box_idx = (i // 3) * 3 + (j // 3)
        return num not in rows[i] and num not in cols[j] and num not in boxes[box_idx]
    
    # Bactracking function to fill each empty cell
    def solve(pos):
        if pos == len(empties):
            return True # All cells are filled
        
        i, j = empties[pos] # Get current empty cell
        box_idx = (i // 3) * 3 + (j // 3)
        
        for num in map(str, range(1, 10)):
            if is_valid(i, j, num):
                # Place the digit
                board[i][j] = num
                rows[i].add(num)
                cols[j].add(num)
                boxes[box_idx].add(num)
                
                # Recursively solve the next cell
                if solve(pos + 1):
                    return True
                
                # Bactrack if placing the digit did not work
                board[i][j] = '.'
                rows[i].remove(num)
                cols[j].remove(num)
                boxes[box_idx].remove(num)
                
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


solve_sudoku(board)
for row in board:
    print(row)


# def is_valid_sudoku(board):
#     rows = [set() for _ in range(9)]
#     cols = [set() for _ in range(9)]
#     boxes = [set() for _ in range(9)]
    
#     for i in range(9):
#         for j in range(9):
#             num = board[i][j]
            
#             if num == '.':
#                 continue
            
#             if num in rows[i]:
#                 return False
#             rows[i].add(num)
            
#             if num in cols[j]:
#                 return False
#             cols[j].add(num)
            
#             box_idx = (i // 3) * 3 + (j // 3)
#             if num in boxes[box_idx]:
#                 return False
#             boxes[box_idx].add(num)
            
#     return True

# board = [
#     ["5","3",".",".","7",".",".",".","."],
#     ["6",".",".","1","9","5",".",".","."],
#     [".","9","8",".",".",".",".","6","."],
#     ["8",".",".",".","6",".",".",".","3"],
#     ["4",".",".","8",".","3",".",".","1"],
#     ["7",".",".",".","2",".",".",".","6"],
#     [".","6",".",".",".",".","2","8","."],
#     [".",".",".","4","1","9",".",".","5"],
#     [".",".",".",".","8",".",".","7","9"]
# ]
# print(is_valid_sudoku(board))   