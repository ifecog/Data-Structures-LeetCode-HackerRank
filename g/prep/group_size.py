from collections import Counter
from math import gcd

def hasGroupsSizeX(deck: list[int]) -> bool:
    freq = Counter(deck)
    counts = list(freq.values())
    
    # Find the GCD of all frequencies
    curr_gcd = counts[0]
    for count in counts[1:]:
        curr_gcd = gcd(curr_gcd, count)
    
    return curr_gcd > 1
    

deck = [1,2,3,4,4,3,2,1]
print(hasGroupsSizeX(deck))