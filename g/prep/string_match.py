"""A permutation perm of n + 1 integers of all the integers in the range [0, n] can be represented as a string s of length n where:

s[i] == 'I' if perm[i] < perm[i + 1], and
s[i] == 'D' if perm[i] > perm[i + 1].
Given a string s, reconstruct the permutation perm and return it. If there are multiple valid permutations perm, return any of them."""

def diStringMatch(s: str) -> list[int]:
    low, high = 0, len(s)
    perm = []
    
    for ch in s:
        if ch == 'I':
            perm.append(low)
            low += 1
        else:
            perm.append(high)
            high -= 1
            
    # Append the lastt remaining number
    perm.append(low)
    return perm

s = "IDID"
print(diStringMatch(s))