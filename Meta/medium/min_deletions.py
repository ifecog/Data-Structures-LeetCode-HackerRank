"""Given a string s, return the minimum number of deletions needed so that every character appears a unique number of times."""
from collections import Counter

def minDeletions(s):
    char_counts = Counter(s)
    used_frequencies = set()
    deletions = 0
    
    for freq in char_counts.values():
        while freq > 0 and freq in used_frequencies:
            freq -= 1
            deletions += 1
        
        used_frequencies.add(freq)
    
    return deletions