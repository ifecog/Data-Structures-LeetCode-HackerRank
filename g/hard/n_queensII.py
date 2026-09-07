"""The n-queens puzzle is the problem of placing n queens on an n x n chessboard such that no two queens attack each other.

Given an integer n, return the number of distinct solutions to the n-queens puzzle."""

import unittest

def totalNQueens(n):
    if n == 0:
        return 1
    
    cols = set()
    diag1 = set()
    diag2 = set()
    count = 0
    
    def backtrack(row):
        nonlocal count
        
        if row == n:
            count += 1
            return
        
        for col in range(n):
            if col in cols or (row - col) in diag1 or (row + col) in diag2:
                continue
            
            cols.add(col)
            diag1.add(row - col)
            diag2.add(row + col)
            
            backtrack(row + 1)
            
            cols.remove(col)
            diag1.remove(row - col)
            diag2.remove(row + col)
    
    backtrack(0)
    return count

print(totalNQueens(4))


class TestTotalNQueens(unittest.TestCase):
    def test_0_value(self):
        self.assertEqual(totalNQueens(0), 1)
    
    def test_4_value(self):
        self.assertEqual(totalNQueens(4), 2)

if __name__ == "__main__":
    unittest.main()