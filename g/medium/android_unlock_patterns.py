"""Android devices have a special lock screen with a 3 x 3 grid of dots. Users can set an "unlock pattern" by connecting the dots in a specific sequence, forming a series of joined line segments where each segment's endpoints are two consecutive dots in the sequence. A sequence of k dots is a valid unlock pattern if both of the following are true:

All the dots in the sequence are distinct.
If the line segment connecting two consecutive dots in the sequence passes through the center of any other dot, the other dot must have previously appeared in the sequence. No jumps through the center non-selected dots are allowed.
For example, connecting dots 2 and 9 without dots 5 or 6 appearing beforehand is valid because the line from dot 2 to dot 9 does not pass through the center of either dot 5 or 6.
However, connecting dots 1 and 3 without dot 2 appearing beforehand is invalid because the line from dot 1 to dot 3 passes through the center of dot 2.
Here are some example valid and invalid unlock patterns:



The 1st pattern [4,1,3,6] is invalid because the line connecting dots 1 and 3 pass through dot 2, but dot 2 did not previously appear in the sequence.
The 2nd pattern [4,1,9,2] is invalid because the line connecting dots 1 and 9 pass through dot 5, but dot 5 did not previously appear in the sequence.
The 3rd pattern [2,4,1,3,6] is valid because it follows the conditions. The line connecting dots 1 and 3 meets the condition because dot 2 previously appeared in the sequence.
The 4th pattern [6,5,4,1,9,2] is valid because it follows the conditions. The line connecting dots 1 and 9 meets the condition because dot 5 previously appeared in the sequence.
Given two integers m and n, return the number of unique and valid unlock patterns of the Android grid lock screen that consist of at least m keys and at most n keys.

Two unlock patterns are considered unique if there is a dot in one sequence that is not in the other, or the order of the dots is different."""

def numberOfPatterns(m, n):
    # skip[i][j] = dot that must be visited before moving i -> j
    skip = [[0] * 10 for _ in range(10)]
    
    skip[1][3] = skip[3][1] = 2
    skip[1][7] = skip[7][1] = 4
    skip[3][9] = skip[9][3] = 6
    skip[7][9] = skip[9][7] = 8
    skip[1][9] = skip[9][1] = skip[3][7] = skip[7][3] = skip[2][8] = skip[8][2] = skip[4][6] = skip[6][4] = 5
    
    visited = [False] * 10
    
    # DFS to count pattern starting frorm curr
    def count_paths(current_dot, current_length):
        # Base Case: If we've reached a length longer than n, stop searching.
        if current_length > n:
            return 0
        
        # If current_length is within [m, n], this path counts as 1 valid pattern.
        # We continue searching though, because this path could get longer!
        valid_patterns = 1 if current_length >= m else 0
        
        visited[current_dot] = True # Mark this dot so we don't reuse it
        
        # Try moving to every possible next dot (1 through 9)
        for next_dot in range(1, 10):
            if not visited[next_dot]:
                # RULE CHECK:
                # Is there a dot between 'current' and 'next'? 
                dot_in_between = skip[current_dot][next_dot]
                
                # Condition: Either there's no dot in between (0),
                # OR the dot in between has already been visited.
                if dot_in_between == 0 or visited[dot_in_between]:
                    valid_patterns += count_paths(next_dot, current_length + 1)
        
        # BACKTRACKING: Unmark the dot so other path combinations can use it.
        visited[current_dot] = False 
        return valid_patterns

    # 3. EXPLOITING SYMMETRY
    # The grid is symmetrical. We don't need to run DFS 9 times.
    total = 0
    
    # Group 1: Corners (1, 3, 7, 9) - All behave the same.
    total += count_paths(1, 1) * 4
    
    # Group 2: Mid-edges (2, 4, 6, 8) - All behave the same.
    total += count_paths(2, 1) * 4
    
    # Group 3: The Center (5) - Unique behavior.
    total += count_paths(5, 1)
    
    return total

print(numberOfPatterns(1, 1))