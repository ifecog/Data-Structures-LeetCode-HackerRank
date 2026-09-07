"""
Given two non-negative integers num1 and num2 represented as strings, return the product of num1 and num2, also represented as a string.

Note: You must not use any built-in BigInteger library or convert the inputs to integer directly.
"""

def multiply(num1, num2):
    if num1 == '0' or num2 == '0':
        return '0'
    
    res = [0] * (len(num1) + len(num2))
    
    num1 = num1[::-1]
    print(num1)
    num2 = num2[::-1]
    
    for i in range(len(num1)):
        for j in range(len(num2)):
            mul = int(num1[i]) * int(num2[j])
            res[i + j] += mul
            
            res[i + j + 1] += res[i + j] // 10
            res[i + j] %= 10
            
    print(res)
    while len(res) > 1 and res[-1] == 0:
        res.pop()
        
    return ''.join(map(str, res[::-1]))
            

# Example usage
num1 = "123"
num2 = "456"
print(multiply(num1, num2))