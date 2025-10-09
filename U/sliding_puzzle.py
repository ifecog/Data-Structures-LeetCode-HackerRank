"""On an 2 x 3 board, there are five tiles labeled from 1 to 5, and an empty square represented by 0. A move consists of choosing 0 and a 4-directionally adjacent number and swapping it.

The state of the board is solved if and only if the board is [[1,2,3],[4,5,0]].

Given the puzzle board board, return the least number of moves required so that the state of the board is solved. If it is impossible for the state of the board to be solved, return -1."""

from collections import deque

def slidingPuzzle(board):
    # Convert board to string
    start = ''.join(str(cell) for row in board for cell in row)
    print(start)
    target = '123450'
    
    # Neighbors for each index in the string representation
    neighbors = {
      0: [1, 3],
      1: [0, 2, 4],
      2: [1, 5],
      3: [0, 4],
      4: [1, 3, 5],
      5: [2, 4]  
    }
    
    queue = deque([(start, 0)])
    visited = set([start])
    
    # queue = deque()
    # visited = set()
    # queue.append((start, 0)) # (current_board_states, number_of_moves)
    # visited.add(start)
    
    while queue:
        state, moves = queue.popleft()
        if state == target:
            return moves
        
        # Find the index of '0 in the string
        zero_index = state.index('0')
        
        for neighbor in neighbors[zero_index]:
            # Convert string to list to perform swap
            new_state = list(state)
            new_state[zero_index], new_state[neighbor] = new_state[neighbor], new_state[zero_index]
            new_state_str = ''.join(new_state)
            
            if new_state_str not in visited:
                visited.add(new_state_str)
                queue.append((new_state_str, moves + 1))
                
    return -1

"""⏱ Time & Space Complexity
Time: O(6!) = 720 (All possible permutations of 6 tiles).

Space: Also O(6!) for visited states and queue."""

# Example usage
print(slidingPuzzle([[4,1,2],[5,0,3]]))  # Output: 5