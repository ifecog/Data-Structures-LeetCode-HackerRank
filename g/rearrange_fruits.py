"""You have two fruit baskets containing n fruits each. You are given two 0-indexed integer arrays basket1 and basket2 representing the cost of fruit in each basket. You want to make both baskets equal. To do so, you can use the following operation as many times as you want:

Choose two indices i and j, and swap the ith fruit of basket1 with the jth fruit of basket2.
The cost of the swap is min(basket1[i], basket2[j]).
Two baskets are considered equal if sorting them according to the fruit cost makes them exactly the same baskets.

Return the minimum cost to make both the baskets equal or -1 if impossible."""

from collections import Counter


def minCost(basket1, basket2):
    freq = Counter(basket1) + Counter(basket2)
    print(freq)
    print(freq.items())
    
    # Check feasibility
    for v in freq.values():
        if v % 2 != 0:
            return -1
    
    c1 = Counter(basket1)
    c2 = Counter(basket2)
    
    extra1, extra2 = [], []
    
    for x in freq:
        diff = c1[x] - c2[x]
        if diff > 0:
            extra1.extend([x] * (diff // 2))
        elif diff < 0:
            extra2.extend([x] * (-diff // 2))
    
    extra1.sort()
    extra2.sort(reverse=True)
    
    global_min = min(freq)
    print(global_min)
    
    cost = 0
    for a, b in zip(extra1, extra2):
        cost += min(min(a, b), 2 * global_min)
    
    return cost


basket1 = [4,2,2,2]
basket2 = [1,4,1,2]
print(minCost(basket1, basket2))        