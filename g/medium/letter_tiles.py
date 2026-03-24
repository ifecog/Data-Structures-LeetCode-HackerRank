"""You have n  tiles, where each tile has one letter tiles[i] printed on it.

Return the number of possible non-empty sequences of letters you can make using the letters printed on those tiles."""

from collections import Counter

def numTilesPossibilities(tiles: str):
    freq = Counter(tiles)
    
    def dfs():
        total = 0
        
        # Try each available character
        for ch in freq:
            if freq[ch] > 0:
                # Choose this ch
                total += 1 # forms a new valid sequence
                
                freq[ch] -= 1
                total += dfs() # extend the sequence
                freq[ch] += 1 # backtkrack
        
        return total
    
    return dfs()