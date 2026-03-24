"""You are given an m x n matrix board, representing the current state of a crossword puzzle. The crossword contains lowercase English letters (from solved words), ' ' to represent any empty cells, and '#' to represent any blocked cells.

A word can be placed horizontally (left to right or right to left) or vertically (top to bottom or bottom to top) in the board if:

It does not occupy a cell containing the character '#'.
The cell each letter is placed in must either be ' ' (empty) or match the letter already on the board.
There must not be any empty cells ' ' or other lowercase letters directly left or right of the word if the word was placed horizontally.
There must not be any empty cells ' ' or other lowercase letters directly above or below the word if the word was placed vertically.
Given a string word, return true if word can be placed in board, or false otherwise."""

def placeWordInCrossword(board: list[list[str]], word: str) -> bool:
    if not board:
        return False
    
    m, n = len(board), len(board[0])
    wlen = len(word)
    
    # Checks if word fits in a 1D list of characters
    def can_place(line, word):
        i = 0
        while i < len(line):
            if line[i] == '#':
                i += 1
                continue
            
            start = i
            # Find continuous segment without '#'
            while i < len(line) and line[i] != '#':
                i += 1
                
            segment = line[start:i]
            if len(segment) == wlen:
                match = True
                for j in range(wlen):
                    if segment[j] != ' ' and segment[j] != word[j]:
                        match = False
                        break
                if match:
                    return True
        
        return False
    
    for r in range(m):
        row = board[r]
        if can_place(row, word) or can_place(row, word[::-1]):
            return True

    # Check vertical placements
    for c in range(n):
        col = [board[r][c] for r in range(m)]
        if can_place(col, word) or can_place(col, word[::-1]):
            return True

    return False

board = [[" ", "#", "a"], [" ", "#", "c"], [" ", "#", "a"]]
word = "ac"

