""""Given two integers a and b, return the sum of the two integers without using the operators + and -."""

def getSum(a, b):
    # 32-bit mask to handle overflow
    mask = 0xFFFFFFFF
    
    while b & mask:
        carry = (a & b) << 1
        a ^= b
        b = carry
    
    return a & mask if b > mask else a


def hammingWeight(n):
    count = 0    
    while n:
        n &= (n - 1)
        count += 1    
    return count


def isPowerOfTwo(n):
    return n > 0 and (n & (n - 1)) == 0


def reverseBits(n):
    res = 0
    for _ in range(32):
        res <<= 1
        
        # Add LSB of n
        res |= (n & 1)
        
        # Shift n right to process next bit
        n >>= 1
    
    return res