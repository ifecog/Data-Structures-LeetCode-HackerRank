"""Given two integers a and b, return the sum of the two integers without using the operators + and -."""

# def getSum(a, b):
#     while b != 0:
#         carry = (a & b) << 1
#         a = a ^ b
#         b = carry
#     return a

def getSum(a, b):
    mask = 0xFFFFFFFF
    while b != 0:
        carry = (a & b) << 1
        a = (a ^ b) & mask
        b = carry & mask
    
    return a if a <= 0x7FFFFFFF else ~(a ^ mask)

print(getSum(2, 3))


"""Masking: The mask 0xFFFFFFFF is used to handle 32-bit integers, ensuring that we only consider the lower 32 bits of the numbers during calculations.

Sum Without Carry: a ^ b computes the sum of the bits without carry.

Carry Calculation: (a & b) << 1 computes the carry and shifts it left by 1 bit to position it correctly for the next addition.

Loop Until No Carry: The loop continues until there is no carry left (b == 0).

Handling Negative Numbers: If the result exceeds the maximum positive 32-bit integer (0x7FFFFFFF), it is converted to its negative equivalent using two's complement by ~(a ^ mask)."""


# Example walkthrough
"""Example: a = 5 (0101), b = 3 (0011)

carry = (0101 & 0011) << 1 = (0001) << 1 = 0010 (2)
a = 0101 ^ 0011 = 0110 (6)
b = 2

carry = (0110 & 0010) << 1 = (0010) << 1 = 0100 (4)
a = 0110 ^ 0010 = 0100 (4)
b = 4

carry = (0100 & 0100) << 1 = (0100) << 1 = 1000 (8)
a = 0100 ^ 0100 = 0000 (0)
b = 8

carry = (0000 & 1000) << 1 = (0000) << 1 = 0
a = 0000 ^ 1000 = 1000 (8)
b = 0 → done, return 8"""