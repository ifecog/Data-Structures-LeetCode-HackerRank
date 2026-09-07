"""You have n boxes. You are given a binary string boxes of length n, where boxes[i] is '0' if the ith box is empty, and '1' if it contains one ball.

In one operation, you can move one ball from a box to an adjacent box. Box i is adjacent to box j if abs(i - j) == 1. Note that after doing so, there may be more than one ball in some boxes.

Return an array answer of size n, where answer[i] is the minimum number of operations needed to move all the balls to the ith box.

Each answer[i] is calculated considering the initial state of the boxes."""

def minOperations(boxes: str) -> list[int]:
    n = len(boxes)
    res = [0] * n
    
    # Left to right
    count = 0
    ops = 0
    for i in range(n):
        res[i] += ops
        if boxes[i] == '1':
            count += 1
        ops += count
    
    # Right to left
    count = 0
    ops = 0
    for i in range(n-1, -1, -1):
        res[i] += ops
        if boxes[i] == '1':
            count += 1
        ops += count
    
    return res

boxes = "110"
print(minOperations(boxes))

import unittest

class TestMinOperations(unittest.TestCase):
    def test_given_example(self):
        self.assertEqual(minOperations("110"), [1, 1, 3])

if __name__ == "__main__":
    unittest.main()