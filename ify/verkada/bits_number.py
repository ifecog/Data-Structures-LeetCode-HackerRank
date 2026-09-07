"""Given a positive integer n, write a function that returns the number of set bits in its binary representation (also known as the Hamming weight)."""

def hammingWeight(n):
    count = 0
    while n:
        count += n & 1 # check if last bit is 1
        n >>= 1
    
    return count


print(hammingWeight(13))