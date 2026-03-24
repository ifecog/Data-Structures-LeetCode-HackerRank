"""Given an array of integers arr, return true if the number of occurrences of each value in the array is unique or false otherwise."""
from collections import Counter

def uniqueOccurrences(arr):
    counter = Counter(arr)
    print(counter)
    unique = set()
    
    for count in counter.values():
        if count in unique:
            return False
        else:
            unique.add(count)
    
    return True


# Example usage
arr = [1,2,2,1,1,3]
print(uniqueOccurrences(arr))