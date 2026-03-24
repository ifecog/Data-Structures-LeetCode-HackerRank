"""The array-form of an integer num is an array representing its digits in left to right order.

For example, for num = 1321, the array form is [1,3,2,1].
Given num, the array-form of an integer, and an integer k, return the array-form of the integer num + k."""

def addToArrayForm(num: list[int], k: int) -> list[int]:
    for i in range(len(num) - 1, -1, -1):
        total = num[i] + k
        num[i] = total % 10
        k = total // 10
        
        if k == 0:
            return num
    
    while k > 0:
        num.insert(0, k % 10)
        k //= 10
    
    return num

num = [1,2,0,0]
k = 34    
print(addToArrayForm(num, k))