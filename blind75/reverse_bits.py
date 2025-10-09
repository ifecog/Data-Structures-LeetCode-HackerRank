"""Reverse bits of a given 32 bits unsigned integer.

Note:

Note that in some languages, such as Java, there is no unsigned integer type. In this case, both input and output will be given as a signed integer type. They should not affect your implementation, as the integer's internal binary representation is the same, whether it is signed or unsigned."""

def reverseBits(n):
    n &= 0xFFFFFFFF
    res = 0
    
    for _ in range(32):
        res = (res << 1) | (n & 1)
        n >>= 1
        
    return res & 0xFFFFFFFF


# Example usage
n = 43261596
print(reverseBits(n))


"""Let’s break this loop:

n & 1 → gets the least significant bit (LSB) of n.

Example: if n = 101101 (binary), n & 1 gives 1.

res << 1 → shifts res left by 1 bit (making space for a new bit on the right).

Think of this as “moving the current bits of res one step to the left.”

| (n & 1) → puts the extracted LSB of n into the rightmost bit of res.

n >>= 1 → shifts n right by 1 bit (removing the LSB we just used).

This makes the next bit of n ready for extraction in the next loop."""