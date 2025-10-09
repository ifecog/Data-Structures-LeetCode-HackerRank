"""You are given a 0-indexed n x n grid where n is odd, and grid[r][c] is 0, 1, or 2.

We say that a cell belongs to the Letter Y if it belongs to one of the following:

    The diagonal starting at the top-left cell and ending at the center cell of the grid.
    The diagonal starting at the top-right cell and ending at the center cell of the grid.
    The vertical line starting at the center cell and ending at the bottom border of the grid.

The Letter Y is written on the grid if and only if:

    All values at cells belonging to the Y are equal.
    All values at cells not belonging to the Y are equal.
    The values at cells belonging to the Y are different from the values at cells not belonging to the Y.

Return the minimum number of operations needed to write the letter Y on the grid given that in one operation you can change the value at any cell to 0, 1, or 2."""

from collections import Counter

def minOperationsToWriteY(grid):
    n = len(grid)                        # Size of the grid (n x n)
    center = n // 2                      # Middle cell coordinates
    y_counts = Counter()                # Counts of values inside the Y shape
    non_y_counts = Counter()            # Counts of values outside the Y shape

    total_y = 0                         # Total number of cells in the Y
    total_non_y = 0                     # Total number of non-Y cells

    for r in range(n):
        for c in range(n):
            val = grid[r][c]            # Value at cell (r, c)
            is_y = False                # Flag to mark if cell is in Y shape

            # Conditions for cell to be part of the Y:
            # 1. Left diagonal: r == c and only the top half (r <= center)
            # 2. Right diagonal: r + c == n - 1 and only the top half
            # 3. Vertical line from center to bottom: c == center and r >= center
            if (r == c and r <= center) or (r + c == n - 1 and r <= center) or (c == center and r >= center):
                is_y = True

            # Count occurrences for Y and non-Y cells
            if is_y:
                y_counts[val] += 1
                total_y += 1
            else:
                non_y_counts[val] += 1
                total_non_y += 1

    min_ops = float('inf')  # Initialize minimum operations to a large number

    # Try all valid combinations of values (0, 1, 2) for Y and non-Y
    for y_val in [0, 1, 2]:
        for non_y_val in [0, 1, 2]:
            if y_val == non_y_val:
                continue  # Y and non-Y must be different values

            # Operations needed = total cells - number of already correct cells
            y_ops = total_y - y_counts[y_val]
            non_y_ops = total_non_y - non_y_counts[non_y_val]
            min_ops = min(min_ops, y_ops + non_y_ops)  # Track minimum ops

    return min_ops  # Return the fewest changes needed


# Example usage
grid = [[1,2,2],[1,1,0],[0,1,0]]
print(minOperationsToWriteY(grid))
