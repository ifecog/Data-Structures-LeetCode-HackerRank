"""A good meal is a meal that contains exactly two different food items with a sum of deliciousness equal to a power of two.

You can pick any two different foods to make a good meal.

Given an array of integers deliciousness where deliciousness[i] is the deliciousness of the i​​​​​​th​​​​​​​​ item of food, return the number of different good meals you can make from this list modulo 109 + 7.

Note that items with different indices are considered different even if they have the same deliciousness value."""
from collections import Counter

def countPairs(deliciousness):
    if not deliciousness:
        return 0
    
    MOD = 10**9 + 7
    freq = {}
    count = 0
    
    powers_of_2 = [2**i for i in range(22)]
    
    for val in deliciousness:
        for p in powers_of_2:
            diff = p - val
            if diff in freq:
                count += freq[diff]
        
        freq[val] = freq.get(val, 0) + 1
    
    return count % MOD


deliciousness = [1,3,5,7,9]
print(countPairs(deliciousness))