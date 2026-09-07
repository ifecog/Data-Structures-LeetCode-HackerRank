"""Given a sorted integer array arr, two integers k and x, return the k closest integers to x in the array. The result should also be sorted in ascending order.

An integer a is closer to x than an integer b if:

|a - x| < |b - x|, or
|a - x| == |b - x| and a < b"""

def findClosestElements(arr: list[int], k: int, x: int) -> list[int]:
    left, right = 0, len(arr) - k
    
    while left < right:
        mid = (left + right) // 2
        
        # Compare which endpoint is farther from x
        if x - arr[mid] > arr[mid + k] - x:
            left = mid + 1
        else:
            right = mid
    
    return arr[left:left + k]


arr = [1,2,3,4,5]
k = 4
x = 3
print(findClosestElements(arr, k, x))
