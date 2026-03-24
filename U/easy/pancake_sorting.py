"""Given an array of integers arr, sort the array by performing a series of pancake flips.

In one pancake flip we do the following steps:

    Choose an integer k where 1 <= k <= arr.length.
    Reverse the sub-array arr[0...k-1] (0-indexed).

For example, if arr = [3,2,1,4] and we performed a pancake flip choosing k = 3, we reverse the sub-array [3,2,1], so arr = [1,2,3,4] after the pancake flip at k = 3.

Return an array of the k-values corresponding to a sequence of pancake flips that sort arr. Any valid answer that sorts the array within 10 * arr.length flips will be judged as correct."""

def pancakeSort(arr):
    n = len(arr)
    res = []
    
    def flip(A, k):
        start, end = 0, k - 1
        while start < end:
            A[start], A[end] = A[end], A[start]
            start += 1
            end -= 1
   
    # Sort the array using pancake flips
    for size in range(n, 1, -1):
        max_idx = arr.index(max(arr[0:size]))
        
        if max_idx == size - 1:
            continue # it is already in place
        
        # Flip max element to front if it's not already in front
        if max_idx != 0:
            flip(arr, max_idx + 1)
            res.append(max_idx + 1)
            
        # Flip it into its correct position
        flip(arr, size)
        res.append(size)
        
    return res


# Example usage
arr = [3,2,4,1]
print(pancakeSort(arr))
        
        
from typing import List

def pancakeSort(arr: List[int]) -> List[int]:
    res = []
    n = len(arr)

    for size in range(n, 1, -1):
        # find index of max element in arr[0:size]
        max_idx = arr.index(size)

        if max_idx == size - 1:
            continue

        # bring max to front
        if max_idx != 0:
            res.append(max_idx + 1)
            arr[:max_idx + 1] = reversed(arr[:max_idx + 1])

        # move max to its correct position
        res.append(size)
        arr[:size] = reversed(arr[:size])

    return res
